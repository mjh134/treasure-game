<script setup>
// 待办清单页（全站最核心的交互）
// 演示知识点：ref 数组状态、computed 统计、v-for 列表、v-if 空状态、
//            父子组件通过 props/emit 配合完成「增 / 改 / 删」
import { ref, computed, onMounted } from 'vue'
import PageShell from '../../components/PageShell.vue'
import BaseCard from '../../components/BaseCard.vue'
import TodoInput from '../../components/TodoInput.vue'
import TodoItem from '../../components/TodoItem.vue'
import Badge from '../../components/Badge.vue'
// 待办数组放在 store 里，切页回来数据还在（见 store/todos.js）
import { todos, addTodo, toggleTodo, removeTodo, loadTodos, loading, loadError } from '../../store/todos.js'

// TodoInput 用 v-model 双向绑定的输入内容
const draft = ref('')
const saving = ref(false)
onMounted(loadTodos)
async function submitTodo(text) {
  if (saving.value) return
  saving.value = true
  try { if (await addTodo(text)) draft.value = '' } finally { saving.value = false }
}

// computed：未完成数量，todos 一变它自动重算
const remaining = computed(() => todos.value.filter((t) => !t.done).length)
</script>

<template>
  <PageShell active="todo">
    <view class="container">
      <view class="h1">我的待办 📝</view>

      <BaseCard>
        <view class="head">
          <text>还剩 </text>
          <Badge :count="remaining" :active="remaining > 0" />
          <text> 项未完成（共 {{ todos.length }} 项）</text>
        </view>

        <!-- 自定义组件 v-model：draft 与输入框双向绑定；点添加时子组件 emit('add', 文本) -->
        <TodoInput v-model="draft" @add="submitTodo" />

        <!-- 有数据才渲染列表，v-for 里每条把数据和事件绑定好 -->
        <view v-if="loading" class="empty">正在加载待办…</view>
        <view v-else-if="loadError" class="empty">{{ loadError }} <text @click="loadTodos">点击重试</text></view>
        <view v-else-if="todos.length" class="list">
          <TodoItem
            v-for="t in todos"
            :key="t.id"
            :todo="t"
            @toggle="toggleTodo"
            @remove="removeTodo"
          />
        </view>
        <view v-else class="empty">清单空了，添加一条试试～</view>
      </BaseCard>
    </view>
  </PageShell>
</template>

<style scoped>
.h1 {
  margin-top: 6px;
  margin-bottom: 18px;
  font-size: 26px;
  font-weight: 700;
}

.head {
  margin-bottom: 14px;
  font-size: 15px;
}

.list {
  display: block;
}

.empty {
  color: var(--muted);
  font-size: 14px;
  text-align: center;
  padding: 12px 0;
}

@media (max-width: 380px) {
  .h1 {
    font-size: 23px;
  }
}
</style>
