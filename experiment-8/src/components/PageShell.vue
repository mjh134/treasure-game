<script setup>
// PageShell.vue —— 每个页面共用的外壳：状态栏 + 页头 + 内容插槽 + 页脚
// 演示知识点：provide/inject（向后代提供主题）、插槽、computed
// 这是 uni-app 迁移新增的组件：因为 uni-app 没有 <RouterView>，需要每页自己包一层外壳。
import { provide, computed } from 'vue'
import AppHeader from './AppHeader.vue'
import AppFooter from './AppFooter.vue'
import { theme, toggleTheme } from '../store/theme.js'

defineProps({
  active: { type: String, default: 'home' } // 当前页面对应的导航 key
})

// 把共享主题 provide 给页头里的 ThemeToggle（原项目由 App.vue 提供）
provide('theme', theme)
provide('toggleTheme', toggleTheme)

// 自定义导航栏时，需要自己给状态栏留出高度（H5 为 0）
const statusBarHeight = uni.getSystemInfoSync().statusBarHeight || 0

// 根节点 class 随主题变化，CSS 变量在 .shell / .shell.dark 里切换
const themeClass = computed(() => theme.value)
</script>

<template>
  <view class="shell" :class="themeClass">
    <view v-if="statusBarHeight" class="status-bar" :style="{ height: statusBarHeight + 'px' }"></view>
    <AppHeader :active="active" />
    <view class="main">
      <slot />
    </view>
    <AppFooter />
  </view>
</template>

<style scoped>
/* 明色主题变量（默认） */
.shell {
  --bg: #f5f6fa;
  --card: #ffffff;
  --text: #1f2430;
  --muted: #6b7280;
  --primary: #4f46e5;
  --primary-soft: #eef0ff;
  --border: #e5e7eb;
  --shadow: 0 6px 20px rgba(31, 36, 48, 0.08);
  --radius: 14px;

  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: var(--bg);
  color: var(--text);
  transition: background-color 0.3s, color 0.3s;
}

/* 暗色主题：只换一组 CSS 变量，子组件自动跟着变 */
.shell.dark {
  --bg: #12141c;
  --card: #1c1f2b;
  --text: #e7e9f0;
  --muted: #9aa0b4;
  --primary: #8b8cff;
  --primary-soft: #262a3d;
  --border: #2b2f3e;
  --shadow: 0 6px 20px rgba(0, 0, 0, 0.4);
  background-color: var(--bg);
}

.main {
  flex: 1;
  padding-top: 24px;
  padding-bottom: 40px;
}
</style>
