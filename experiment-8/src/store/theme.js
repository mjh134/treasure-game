// store/theme.js —— 跨页面共享的明/暗主题状态
// 原 Vue 项目用 provide/inject 在单个应用里共享主题；
// uni-app 每个页面是独立实例，所以把状态放到模块里，再由 PageShell 统一 provide。
// 演示知识点：ref 模块级状态、watchEffect、uni 本地存储
import { ref, watchEffect } from 'vue'

const STORAGE_KEY = 'xiaodaiban-theme'

function readSavedTheme() {
  try {
    return uni.getStorageSync(STORAGE_KEY) === 'dark' ? 'dark' : 'light'
  } catch (e) {
    return 'light'
  }
}

// 所有页面共用同一个 ref
export const theme = ref(readSavedTheme())

export function toggleTheme() {
  theme.value = theme.value === 'light' ? 'dark' : 'light'
}

// watchEffect：theme 一变就自动写入本地存储（刷新/切页后仍保持主题）
watchEffect(() => {
  try {
    uni.setStorageSync(STORAGE_KEY, theme.value)
  } catch (e) {
    // 隐私模式等场景下存储可能不可用，忽略即可
  }
})
