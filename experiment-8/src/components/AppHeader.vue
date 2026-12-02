<script setup>
// AppHeader.vue —— 页头：左边站点名，右边导航 + 主题按钮
// 演示知识点：组件嵌套（引入 NavBar、ThemeToggle）、props 逐层传递
import NavBar from './NavBar.vue'
import ThemeToggle from './ThemeToggle.vue'

defineProps({
  active: { type: String, default: 'home' }
})
</script>

<template>
  <view class="header">
    <view class="container inner">
      <text class="logo">✅ 小待办</text>
      <view class="right">
        <NavBar :active="active" />
        <ThemeToggle />
      </view>
    </view>
  </view>
</template>

<style scoped>
.header {
  background-color: var(--card);
  border-bottom: 1px solid var(--border);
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

.inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 60px;
}

.logo {
  font-weight: 700;
  font-size: 18px;
  color: var(--text);
  white-space: nowrap;
}

.right {
  display: flex;
  align-items: center;
}

@media (max-width: 380px) {
  .logo {
    font-size: 16px;
  }
}
</style>
