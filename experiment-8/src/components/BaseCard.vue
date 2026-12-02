<script setup>
// BaseCard.vue —— 通用卡片外壳
// 演示知识点：默认插槽（内容完全由父组件决定，这里只负责“卡片”外观）
</script>

<template>
  <view class="card box">
    <slot />
  </view>
</template>

<style scoped>
.card {
  background-color: var(--card);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  margin-bottom: 16px;
}

.box {
  padding: 20px;
}
</style>
