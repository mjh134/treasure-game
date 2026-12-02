<script setup>
// TodoItem.vue —— 单条待办
// 演示知识点：props 接收一条数据、emit 抛 toggle / remove 事件、动态 class
// 跨端注意：小程序没有原生 input[type=checkbox]，改用 uni-app 的 <checkbox-group> + <checkbox>。
defineProps({
  todo: { type: Object, required: true } // { id, text, done }
})
const emit = defineEmits(['toggle', 'remove'])
</script>

<template>
  <view class="item" :class="{ done: todo.done }">
    <view class="left">
      <!-- 勾选时把这条的 id 抛给父组件去切换状态 -->
      <checkbox-group class="cb" @change="emit('toggle', todo.id)">
        <checkbox :checked="todo.done" color="#4f46e5" />
      </checkbox-group>
      <text class="text">{{ todo.text }}</text>
    </view>
    <view class="del" hover-class="del-hover" @click="emit('remove', todo.id)">删除</view>
  </view>
</template>

<style scoped>
.item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 10px;
  margin-bottom: 8px;
  background-color: var(--card);
}

.left {
  display: flex;
  align-items: center;
  flex: 1;
  min-width: 0;
}

.cb {
  display: flex;
  align-items: center;
  margin-right: 10px;
}

.text {
  font-size: 15px;
  word-break: break-all;
}

/* 完成后加删除线、变灰 */
.done .text {
  text-decoration: line-through;
  color: var(--muted);
}

.del {
  margin-left: 10px;
  color: #e5484d;
  font-size: 13px;
  white-space: nowrap;
}

.del-hover {
  opacity: 0.6;
}
</style>
