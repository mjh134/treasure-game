// H5 同源访问；其他平台需将地址改为设备可访问的后端地址。
// #ifdef H5
const baseUrl = ''
// #endif
// #ifndef H5
const baseUrl = 'http://127.0.0.1:3000'
// #endif
export function request(path, method = 'GET', data) {
  return new Promise((resolve, reject) => uni.request({
    url: baseUrl + '/api' + path, method, data,
    success(response) {
      if (response.statusCode >= 200 && response.statusCode < 300) resolve(response.data)
      else reject(new Error(response.data?.error || (typeof response.data?.detail === 'string' ? response.data.detail : '请求数据有误')))
    },
    fail() { reject(new Error('无法连接后端，请确认服务已启动')) }
  }))
}
export function showError(error) { uni.showToast({ title: error.message || '操作失败', icon: 'none', duration: 3000 }) }
