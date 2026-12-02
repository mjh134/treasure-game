import { ref } from 'vue'
import { request, showError } from '../api.js'
export const msgs = ref([])
export const loading = ref(false)
export const loadError = ref('')
export async function loadMessages() {
  loading.value = true; loadError.value = ''
  try { msgs.value = await request('/messages') } catch (error) { loadError.value = error.message } finally { loading.value = false }
}
export async function addMessage(form) {
  try { msgs.value.push(await request('/messages', 'POST', form)); return true } catch (error) { showError(error); return false }
}
