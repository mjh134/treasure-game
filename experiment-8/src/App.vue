<script>
// App.vue —— 应用入口（所有页面共享）
// 演示知识点：应用生命周期 onLaunch / onShow / onHide、全局样式
export default {
  onLaunch() {
    console.log('小待办 App Launch')
  },
  onShow() {
    console.log('小待办 App Show')
  },
  onHide() {
    console.log('小待办 App Hide')
  }
}
</script>

<style>
/* 全局样式：CSS 变量、page、容器等。
   uni-app 会把这里的样式编译成各端的全局样式（App.vue 的 style 是全局的）。 */
@import './styles/main.css';
</style>
