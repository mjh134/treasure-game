<script setup>
// ThemeToggle.vue —— 明/暗主题切换按钮
// 演示知识点：inject 使用祖先 provide 的值（PageShell 提供）、事件绑定、三元表达式
import { inject } from 'vue'

const theme = inject('theme') // PageShell 提供的 ref
const toggleTheme = inject('toggleTheme') // PageShell 提供的函数
</script>

<template>
  <view class="theme-btn" hover-class="theme-btn-hover" @click="toggleTheme">
    <text>{{ theme === 'light' ? '🌙 暗色' : '☀️ 亮色' }}</text>
  </view>
</template>

<style scoped>
.theme-btn {
  margin-left: 10px;
  padding: 5px 12px;
  border-radius: 999px;
  background-color: var(--primary-soft);
  color: var(--primary);
  font-size: 13px;
  white-space: nowrap;
}

.theme-btn-hover {
  opacity: 0.75;
}

@media (max-width: 380px) {
  .theme-btn {
    margin-left: 6px;
    padding: 5px 9px;
    font-size: 12px;
  }
}
</style>
