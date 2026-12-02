<script setup>
// AboutForm.vue —— 关于页的留言表单
// 演示知识点：reactive 管理表单、v-model（input/textarea）、computed 校验、
//            watch 侦听器、emit 提交给父组件
import { reactive, computed, watch, ref } from 'vue'
import BaseButton from './BaseButton.vue'

const props = defineProps({ submitMessage: { type: Function, required: true } })
const saving = ref(false)

const form = reactive({ name: '', msg: '' })
const tried = ref(false) // 是否点过发送（用来控制提示什么时候出现）

// 两个都填了才能发送（计算属性）
const canSend = computed(() => form.name.trim() !== '' && form.msg.trim() !== '')

// 侦听器：名字一变就在控制台打印（演示 watch 的副作用）
watch(
  () => form.name,
  (n) => console.log('正在输入名字：', n)
)

async function send() {
  if (saving.value) return
  if (!canSend.value) {
    tried.value = true // 点过但未填全，才显示提示
    return
  }
  tried.value = false
  saving.value = true
  try {
    if (await props.submitMessage({ ...form })) { form.name = ''; form.msg = '' }
  } finally { saving.value = false }
}
</script>

<template>
  <view class="form">
    <view class="field">
      <text class="label">你的名字</text>
      <input v-model="form.name" class="control" maxlength="50" placeholder="比如：小明" />
    </view>
    <view class="field">
      <text class="label">留言（{{ form.msg.length }} 字）</text>
      <textarea
        v-model="form.msg"
        class="control textarea"
        placeholder="写点什么…"
        :maxlength="1000"
      />
    </view>
    <view class="actions">
      <BaseButton @click="send">发送</BaseButton>
      <text v-if="tried && !canSend" class="hint">名字和留言都要填写哦</text>
    </view>
  </view>
</template>

<style scoped>
.field {
  margin-bottom: 16px;
}

.label {
  display: block;
  font-size: 14px;
  margin-bottom: 6px;
  color: var(--muted);
}

.control {
  width: 100%;
  height: 40px;
  padding: 0 12px;
  border: 1px solid var(--border);
  border-radius: 10px;
  background-color: var(--bg);
  color: var(--text);
  font-size: 14px;
  font-family: inherit;
}

.textarea {
  height: 140px;
  padding: 10px 12px;
  line-height: 1.6;
}

.actions {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
}

.hint {
  margin-left: 10px;
  font-size: 13px;
  color: var(--muted);
}
</style>
