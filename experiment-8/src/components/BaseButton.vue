<script setup>
// BaseButton.vue —— 一个可复用的按钮
// 演示知识点：默认插槽 <slot>（按钮文字由父组件写进来）、defineEmits 向上抛 click 事件
// 用 <view> 而不是原生 <button>：各端原生 button 的默认样式差异较大，view 更好统一。
defineEmits(['click'])
</script>

<template>
  <view class="btn" hover-class="btn-hover" @click="$emit('click')">
    <slot /> <!-- 父组件写的按钮文字出现在这里 -->
  </view>
</template>

<style scoped>
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 8px 16px;
  border-radius: 999px;
  background-color: var(--primary);
  color: #ffffff;
  font-size: 14px;
  line-height: 1.4;
  white-space: nowrap;
}

.btn-hover {
  opacity: 0.85;
}
</style>
