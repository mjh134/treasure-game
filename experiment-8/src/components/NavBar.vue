<script setup>
// NavBar.vue —— 顶部导航：三个页面的链接
// 原项目用 <RouterLink>；uni-app 没有 vue-router，改用 pages.json 注册页面 + uni.reLaunch 跳转。
// 演示知识点：v-for、动态 class 高亮当前页、uni 路由 API
const props = defineProps({
  active: { type: String, default: 'home' }
})

const links = [
  { key: 'home', label: '首页', url: '/pages/index/index' },
  { key: 'todo', label: '待办', url: '/pages/todo/todo' },
  { key: 'about', label: '关于', url: '/pages/about/about' },
  { key: 'chat', label: '问答', url: '/pages/chat/chat' }
]

function go(item) {
  if (item.key === props.active) return
  // reLaunch：关闭所有页面后打开目标页，适合这种平级的顶部导航
  uni.reLaunch({ url: item.url })
}
</script>

<template>
  <view class="links">
    <view
      v-for="item in links"
      :key="item.key"
      class="link"
      :class="{ active: active === item.key }"
      hover-class="link-hover"
      @click="go(item)"
    >
      {{ item.label }}
    </view>
  </view>
</template>

<style scoped>
.links {
  display: flex;
  align-items: center;
}

.link {
  font-size: 14px;
  color: var(--muted);
  padding: 4px 2px;
  margin-left: 12px;
  border-bottom: 2px solid transparent;
}

.link:first-child {
  margin-left: 0;
}

.link.active {
  color: var(--primary);
  border-bottom-color: var(--primary);
  font-weight: 600;
}

.link-hover {
  opacity: 0.7;
}

@media (max-width: 380px) {
  .link {
    font-size: 13px;
    margin-left: 8px;
  }
}
</style>
