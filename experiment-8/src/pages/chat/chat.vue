<script setup>
import { ref } from 'vue'
import PageShell from '../../components/PageShell.vue'
import BaseCard from '../../components/BaseCard.vue'

const question = ref('')
const code = ref('')
const answer = ref('')
const error = ref('')
const busy = ref(false)

function ask() {
  if (busy.value) return
  if (!question.value.trim() || !code.value) {
    error.value = '请输入访问码和问题'; return
  }
  busy.value = true; answer.value = ''; error.value = ''
  uni.request({
    url: '/api/chat', method: 'POST', timeout: 40000,
    header: { 'X-Access-Code': code.value },
    data: { question: question.value.trim() },
    success(response) {
      if (response.statusCode === 200) answer.value = response.data.answer
      else error.value = typeof response.data?.detail === 'string' ? response.data.detail : '请求失败，请稍后再试'
    },
    fail() { error.value = '无法连接问答服务，请确认后端已启动' },
    complete() { busy.value = false }
  })
}
</script>

<template>
  <PageShell active="chat">
    <view class="container">
      <view class="heading">网站问答</view>
      <BaseCard>
        <view class="intro">想了解小待办怎么用？可以在这里提问。</view>
        <view class="label">访问码</view>
        <input v-model="code" password maxlength="128" class="field" placeholder="请输入课程演示访问码" />
        <view class="label">你的问题</view>
        <textarea v-model="question" maxlength="300" class="field question" placeholder="例如：怎么添加待办？" />
        <view class="counter">{{ question.length }} / 300</view>
        <button class="send" :disabled="busy" @click="ask">{{ busy ? '正在回答…' : '发送问题' }}</button>
        <view v-if="error" class="error">{{ error }}</view>
        <view v-if="answer" class="answer"><view class="label">回答</view><text>{{ answer }}</text></view>
      </BaseCard>
      <view class="tip">每次只发送当前问题，请勿输入个人敏感信息。</view>
    </view>
  </PageShell>
</template>

<style scoped>
.heading { font-size: 26px; font-weight: 700; margin: 6px 0 18px; }
.intro, .tip, .counter { color: var(--muted); font-size: 14px; }
.label { font-weight: 600; margin: 18px 0 6px; }
.field { width: 100%; border: 1px solid var(--border); border-radius: 9px; padding: 10px 12px; background: var(--bg); color: var(--text); font-size: 15px; }
input.field { height: 44px; }
.question { height: 120px; }
.counter { text-align: right; }
.send { background: var(--primary); color: white; font-size: 15px; margin: 12px 0 0; }
.error { color: #c33; margin-top: 14px; }
.answer { margin-top: 20px; white-space: pre-wrap; word-break: break-word; }
.tip { margin-top: 18px; }
</style>
