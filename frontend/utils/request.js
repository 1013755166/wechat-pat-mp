/**
 * API 基础地址
 * - H5 开发可用相对路径走 vite proxy
 * - 微信小程序需填写本机局域网 IP，如 http://192.168.1.100:8000
 * - 模拟器可用 http://127.0.0.1:8000
 */
// #ifdef H5
const BASE_URL = ''
// #endif
// #ifndef H5
const BASE_URL = 'http://127.0.0.1:8000'
// #endif

/**
 * 统一请求封装：自动带 Bearer Token，统一处理业务错误与 401
 */
export function request(options) {
  const token = uni.getStorageSync('token') || ''
  const header = {
    'Content-Type': 'application/json',
    ...(options.header || {})
  }
  if (token) {
    header['Authorization'] = `Bearer ${token}`
  }

  return new Promise((resolve, reject) => {
    uni.request({
      url: BASE_URL + options.url,
      method: options.method || 'GET',
      data: options.data,
      header,
      success: (res) => {
        const status = res.statusCode
        const body = res.data || {}

        // 401：跳转登录
        if (status === 401) {
          uni.removeStorageSync('token')
          uni.removeStorageSync('staff')
          uni.showToast({ title: '请重新登录', icon: 'none' })
          setTimeout(() => {
            uni.reLaunch({ url: '/pages/login/login' })
          }, 500)
          reject(body)
          return
        }

        // 业务成功
        if (status === 200 && body.code === 0) {
          resolve(body.data)
          return
        }

        // HTTPException detail 可能直接是 {code,message,data}
        const msg =
          (body.detail && body.detail.message) ||
          body.message ||
          '请求失败'
        uni.showToast({ title: msg, icon: 'none', duration: 2500 })
        reject(body.detail || body)
      },
      fail: (err) => {
        uni.showToast({ title: '提交失败，请重试', icon: 'none' })
        reject(err)
      }
    })
  })
}

export function get(url, data) {
  return request({ url, method: 'GET', data })
}

export function post(url, data) {
  return request({ url, method: 'POST', data })
}
