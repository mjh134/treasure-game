import json
import os
from pathlib import Path
from threading import Lock
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, StrictBool
from .chat import router as chat_router

class ChatBodyLimit:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http' or scope['path'] != '/api/chat':
            return await self.app(scope, receive, send)
        parts, size = [], 0
        while True:
            message = await receive()
            if message['type'] == 'http.disconnect':
                return
            part = message.get('body', b'')
            size += len(part)
            if size > 2048:
                await Response('请求内容过大', status_code=413)(scope, receive, send)
                return
            parts.append(part)
            if not message.get('more_body', False):
                break
        async def replay():
            return {'type': 'http.request', 'body': b''.join(parts), 'more_body': False}
        await self.app(scope, replay, send)

app = FastAPI(title="小待办 API")
app.add_middleware(ChatBodyLimit)
app.include_router(chat_router)
data_file = Path(os.environ.get("DATA_FILE", Path(__file__).parent / "data.json"))
lock = Lock()
initial = {"todos": [
    {"id": "1", "text": "熟悉 Vue 基本语法", "done": True},
    {"id": "2", "text": "做出一版待办页面", "done": False},
    {"id": "3", "text": "提交实验报告", "done": False},
], "messages": []}


class TodoInput(BaseModel):
    text: str


class TodoUpdate(BaseModel):
    done: StrictBool


class MessageInput(BaseModel):
    name: str
    msg: str


def read_data():
    if not data_file.exists():
        return json.loads(json.dumps(initial, ensure_ascii=False))
    return json.loads(data_file.read_text(encoding="utf-8"))


def write_data(data):
    data_file.parent.mkdir(parents=True, exist_ok=True)
    temporary = data_file.with_suffix('.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(data_file)


def checked(value, limit, message):
    value = value.strip()
    if not value or len(value) > limit:
        raise HTTPException(status_code=400, detail=message)
    return value


@app.get('/api/todos')
def list_todos():
    with lock:
        return read_data()['todos']


@app.post('/api/todos', status_code=201)
def add_todo(body: TodoInput):
    text = checked(body.text, 200, '待办内容须为 1 至 200 个字符')
    with lock:
        data = read_data()
        todo = {'id': str(uuid4()), 'text': text, 'done': False}
        data['todos'].append(todo)
        write_data(data)
    return todo


@app.patch('/api/todos/{todo_id}')
def update_todo(todo_id: str, body: TodoUpdate):
    with lock:
        data = read_data()
        todo = next((item for item in data['todos'] if item['id'] == todo_id), None)
        if todo is None:
            raise HTTPException(status_code=404, detail='待办不存在')
        todo['done'] = body.done
        write_data(data)
        return todo


@app.delete('/api/todos/{todo_id}', status_code=204)
def delete_todo(todo_id: str):
    with lock:
        data = read_data()
        todo = next((item for item in data['todos'] if item['id'] == todo_id), None)
        if todo is None:
            raise HTTPException(status_code=404, detail='待办不存在')
        data['todos'].remove(todo)
        write_data(data)
    return Response(status_code=204)


@app.get('/api/messages')
def list_messages():
    with lock:
        return read_data()['messages']


@app.post('/api/messages', status_code=201)
def add_message(body: MessageInput):
    name = checked(body.name, 50, '名字须为 1 至 50 个字符')
    msg = checked(body.msg, 1000, '留言须为 1 至 1000 个字符')
    with lock:
        data = read_data()
        message = {'id': str(uuid4()), 'name': name, 'msg': msg}
        data['messages'].append(message)
        write_data(data)
    return message


static_dir = Path(__file__).resolve().parent.parent / 'dist' / 'build' / 'h5'
if static_dir.exists():
    app.mount('/', StaticFiles(directory=static_dir, html=True), name='h5')
