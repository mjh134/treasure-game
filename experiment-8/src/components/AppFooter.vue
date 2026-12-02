<script setup>
// AppFooter.vue —— 页脚
// 演示知识点：插值表达式、computed 计算属性
import { computed } from 'vue'

const year = computed(() => new Date().getFullYear())
</script>

<template>
  <view class="footer">
    <view class="container">
      <text class="copy">© {{ year }} 小待办 · 用 Vue 3 + uni-app 做的课程实验 · 仅用于学习</text>
    </view>
  </view>
</template>

<style scoped>
.footer {
  background-color: var(--card);
  border-top: 1px solid var(--border);
  padding-top: 18px;
  padding-bottom: 18px;
  text-align: center;
}

.container {
  width: 100%;
  max-width: 900px;
  margin-left: auto;
  margin-right: auto;
  padding-left: 16px;
  padding-right: 16px;
  box-sizing: border-box;
}

.copy {
  font-size: 13px;
  color: var(--muted);
}
</style>
