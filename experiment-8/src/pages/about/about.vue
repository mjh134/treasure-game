<script setup>
// 关于页：站点简介 + 留言表单
// 演示知识点：ref 数组、v-for、子组件 emit 提交后父组件把留言加入列表、插槽
import { onMounted } from 'vue'
import PageShell from '../../components/PageShell.vue'
import BaseCard from '../../components/BaseCard.vue'
import AboutForm from '../../components/AboutForm.vue'
import Badge from '../../components/Badge.vue'
// 留言数组放在 store 里，切页回来还在（见 store/messages.js）
import { msgs, addMessage, loadMessages, loading, loadError } from '../../store/messages.js'

onMounted(loadMessages)
</script>

<template>
  <PageShell active="about">
    <view class="container">
      <view class="h1">关于这个小站 ℹ️</view>

      <BaseCard>
        <view class="p">
          这是一个用
          <text class="strong">Vue 3 + uni-app</text>
          做的小应用，使用 FastAPI 后端保存待办和留言，并提供网站问答。
        </view>
        <view class="kp">
          用到的知识点：ref、reactive、computed、watch、v-if、v-for、v-model、props、emit、slot、provide/inject、生命周期、uni 路由
        </view>
      </BaseCard>

      <BaseCard>
        <view class="h2">
          <text>给我留言 </text>
          <Badge :count="msgs.length" :active="msgs.length > 0" />
        </view>
        <!-- AboutForm 内部用 reactive+v-model 收集，提交时 emit，这里接收并加入列表 -->
        <AboutForm :submit-message="addMessage" />

        <view v-if="loading" class="none">正在加载留言…</view>
        <view v-else-if="loadError" class="none">{{ loadError }} <text @click="loadMessages">点击重试</text></view>
        <view v-else-if="msgs.length" class="msgs">
          <view v-for="m in msgs" :key="m.id" class="msg">
            <text class="name">{{ m.name }}</text>
            <text>：{{ m.msg }}</text>
          </view>
        </view>
        <view v-else class="none">还没有留言。</view>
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

.h2 {
  margin-bottom: 12px;
  font-size: 18px;
  font-weight: 700;
}

.p {
  font-size: 15px;
}

.strong {
  font-weight: 700;
}

.kp {
  margin-top: 8px;
  color: var(--muted);
  font-size: 14px;
}

.msgs {
  margin-top: 14px;
}

.msg {
  margin-bottom: 6px;
  font-size: 14px;
  word-break: break-all;
}

.name {
  font-weight: 700;
}

.none {
  color: var(--muted);
  font-size: 14px;
}

@media (max-width: 380px) {
  .h1 {
    font-size: 23px;
  }
}
</style>
