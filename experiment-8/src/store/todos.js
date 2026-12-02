import { ref } from 'vue'
import { request, showError } from '../api.js'
export const todos = ref([])
export const loading = ref(false)
export const loadError = ref('')
export async function loadTodos() {
  loading.value = true; loadError.value = ''
  try { todos.value = await request('/todos') } catch (error) { loadError.value = error.message } finally { loading.value = false }
}
export async function addTodo(text) {
  try { todos.value.push(await request('/todos', 'POST', { text })); return true } catch (error) { showError(error); return false }
}
export async function toggleTodo(id) {
  const todo = todos.value.find(item => item.id === id)
  if (!todo) return
  try { Object.assign(todo, await request('/todos/' + id, 'PATCH', { done: !todo.done })) } catch (error) { showError(error); await loadTodos() }
}
export async function removeTodo(id) {
  try { await request('/todos/' + id, 'DELETE'); todos.value = todos.value.filter(item => item.id !== id) } catch (error) { showError(error) }
}
