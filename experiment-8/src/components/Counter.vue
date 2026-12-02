<script setup>
// Counter.vue —— 计数器
// 演示知识点：ref 响应式、computed 计算属性（double 随 count 自动更新）、复用子组件
import { ref, computed } from 'vue'
import BaseButton from './BaseButton.vue'
import Badge from './Badge.vue'

const count = ref(0)
const double = computed(() => count.value * 2) // 依赖 count，count 变它自动重算

function add() {
  count.value++
}
function reset() {
  count.value = 0
}
</script>

<template>
  <view class="counter">
    <view class="line">
      <text>计数：</text>
      <Badge :count="count" :active="count > 0" />
      <text class="gap-left">双倍：</text>
      <text class="strong">{{ double }}</text>
    </view>
    <view class="row">
      <BaseButton @click="add">+1</BaseButton>
      <view class="btn-gap">
        <BaseButton @click="reset">归零</BaseButton>
      </view>
    </view>
  </view>
</template>

<style scoped>
.line {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  margin-bottom: 12px;
  font-size: 15px;
}

.gap-left {
  margin-left: 12px;
}

.strong {
  font-weight: 700;
}

.row {
  display: flex;
  align-items: center;
}

.btn-gap {
  margin-left: 10px;
}
</style>
