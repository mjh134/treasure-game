<script setup>
// Greeting.vue —— 根据是否传入名字显示不同问候
// 演示知识点：props、v-if / v-else 条件渲染、插值
defineProps({
  name: { type: String, default: '' }
})
</script>

<template>
  <view v-if="name" class="greeting">你好，{{ name }}！👋</view>
  <view v-else class="greeting">你好，访客！点击右边按钮告诉我你是谁～</view>
</template>

<style scoped>
.greeting {
  flex: 1;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.5;
}
</style>
