<script setup>
// 首页：打招呼 + 计数器
// 演示知识点：ref、事件处理、生命周期 onMounted、组件复用与插槽传内容
import { ref, onMounted } from 'vue'
import PageShell from '../../components/PageShell.vue'
import BaseCard from '../../components/BaseCard.vue'
import Greeting from '../../components/Greeting.vue'
import Counter from '../../components/Counter.vue'
import BaseButton from '../../components/BaseButton.vue'

const name = ref('')
function greet() {
  name.value = name.value ? '' : '同学' // 有名字就清空，没名字就设为「同学」
}

onMounted(() => {
  console.log('首页已挂载')
})
</script>

<template>
  <PageShell active="home">
    <view class="container">
      <view class="h1">欢迎来玩「小待办」✨</view>

      <BaseCard>
        <view class="row">
          <!-- 把 name 通过 props 传给 Greeting；按钮文字放在 BaseButton 的插槽里 -->
          <Greeting :name="name" />
          <view class="greet-btn">
            <BaseButton @click="greet">{{ name ? '重置' : '打个招呼' }}</BaseButton>
          </view>
        </view>
      </BaseCard>

      <BaseCard>
        <view class="h3">这是个计数器（演示 ref + computed）</view>
        <Counter />
      </BaseCard>

      <view class="tip">顶部点「待办」去管理清单，点「关于」看简介和留言表单。</view>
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

.h3 {
  margin-bottom: 12px;
  font-size: 16px;
  font-weight: 700;
}

.row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
}

.greet-btn {
  margin-left: 12px;
}

.tip {
  margin-top: 18px;
  color: var(--muted);
  font-size: 14px;
}

@media (max-width: 380px) {
  .h1 {
    font-size: 23px;
  }

  .greet-btn {
    margin-top: 10px;
    margin-left: 0;
  }
}
</style>
