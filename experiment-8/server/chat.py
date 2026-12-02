"""网站问答：单进程、本地或受保护环境下使用。"""
import asyncio
import hmac
import os
import sqlite3
import time
from collections import defaultdict, deque
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

import httpx
from fastapi import APIRouter, Header, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

router = APIRouter()
running = asyncio.Lock()
attempts = defaultdict(deque)
SYSTEM = ('你是小待办网站的使用助手，只回答关于这个网站的问题。'
          '网站有首页、待办、关于和问答四个页面。首页有问候和计数器；'
          '待办页可添加、完成或删除待办；关于页可查看简介和提交留言。'
          '如果问题与网站无关，请礼貌地建议用户询问网站功能。回答简短，'
          '不要声称能查看用户数据或替用户操作。')


class Question(BaseModel):
    model_config = ConfigDict(extra='forbid', str_strip_whitespace=True)
    question: str = Field(min_length=1, max_length=300)


def charge_attempt():
    # 先计入额度再请求上游；即使上游超时也不退还，避免重试导致超支。
    path = Path(os.environ.get('CHAT_QUOTA_FILE', Path(__file__).parent / 'chat-quota.sqlite3'))
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path, timeout=5, isolation_level=None)) as db:
        db.execute('CREATE TABLE IF NOT EXISTS quota (day TEXT PRIMARY KEY, count INTEGER NOT NULL)')
        db.execute('BEGIN IMMEDIATE')
        day = datetime.now(timezone.utc).date().isoformat()
        row = db.execute('SELECT count FROM quota WHERE day=?', (day,)).fetchone()
        if row and row[0] >= 10:
            db.rollback()
            raise HTTPException(429, '今日问答次数已用完，请明天再试')
        db.execute('INSERT INTO quota VALUES (?, 1) ON CONFLICT(day) DO UPDATE SET count=count+1', (day,))
        db.commit()


@router.post('/api/chat')
async def chat(body: Question, request: Request, x_access_code: str = Header(default='', max_length=128)):
    # 忽略客户端伪造的转发头；部署时务必只运行一个 worker。
    ip = request.client.host if request.client else 'unknown'
    now = time.monotonic()
    # 限制认证尝试；定期清除过期地址，避免列表无限增长。
    for key in list(attempts):
        if not attempts[key] or now - attempts[key][-1] > 60:
            del attempts[key]
    if len(attempts) >= 1000 and ip not in attempts:
        raise HTTPException(429, '请求过多，请稍后再试')
    history = attempts[ip]
    while history and now - history[0] >= 60:
        history.popleft()
    if len(history) >= 3:
        raise HTTPException(429, '请求过于频繁，请稍后再试')
    history.append(now)
    key = os.environ.get('DEEPSEEK_API_KEY', '')
    access_code = os.environ.get('CHAT_ACCESS_CODE', '')
    if not key or len(access_code) < 16:
        raise HTTPException(503, '问答服务尚未配置')
    if not hmac.compare_digest(x_access_code.encode(), access_code.encode()):
        raise HTTPException(403, '访问码不正确')
    if running.locked():
        raise HTTPException(429, '当前有人正在提问，请稍后再试')
    async with running:
        charge_attempt()
        try:
            async with httpx.AsyncClient(timeout=httpx.Timeout(30.0, connect=8.0), trust_env=True) as client:
                response = await client.post('https://api.deepseek.com/chat/completions',
                    headers={'Authorization': 'Bearer ' + key}, json={
                        'model': 'deepseek-flash', 'thinking': {'type': 'disabled'},
                        'messages': [{'role': 'system', 'content': SYSTEM},
                                     {'role': 'user', 'content': body.question}],
                        'max_tokens': 256, 'stream': False})
                response.raise_for_status()
                answer = response.json()['choices'][0]['message']['content']
                if not isinstance(answer, str) or not answer.strip():
                    raise ValueError('empty answer')
                return {'answer': answer[:2000]}
        except (httpx.HTTPError, KeyError, IndexError, ValueError, TypeError):
            raise HTTPException(502, '问答服务暂时不可用，请稍后再试') from None
