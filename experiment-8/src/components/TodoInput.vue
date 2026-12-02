<script setup>
// TodoInput.vue —— 添加待办的输入框
// 演示知识点：defineModel（自定义组件的 v-model）、emit 把新文本交给父组件、回车事件
// 原项目的 @keyup.enter 在小程序端不是有效事件，这里改用 @confirm（回车/手机键盘“完成”都能触发）。
import BaseButton from './BaseButton.vue'

const text = defineModel({ type: String, default: '' }) // 与父组件双向绑定的输入内容
const emit = defineEmits(['add'])

function submit() {
  const value = text.value.trim()
  if (!value) return
  emit('add', value) // 通知父组件（TodoView）新增一条
}
</script>

<template>
  <view class="add">
    <input
      v-model="text"
      class="input"
      placeholder="输入待办，回车或点添加"
      confirm-type="done"
      @confirm="submit"
    />
    <BaseButton @click="submit">添加</BaseButton>
  </view>
</template>

<style scoped>
.add {
  display: flex;
  align-items: center;
  margin-bottom: 16px;
}

.input {
  flex: 1;
  height: 40px;
  padding: 0 12px;
  margin-right: 10px;
  border: 1px solid var(--border);
  border-radius: 10px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
}
</style>
