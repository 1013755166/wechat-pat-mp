/**
 * 统一请求封装
 * 真机调试请把 app.js 里的 baseUrl 改成电脑局域网 IP
 */
function request(options) {
  const app = getApp()
  const baseUrl = (app && app.globalData && app.globalData.baseUrl) || 'http://127.0.0.1:8000'
  const token = wx.getStorageSync('token') || ''
  const header = Object.assign(
    { 'Content-Type': 'application/json' },
    options.header || {}
  )
  if (token) {
    header['Authorization'] = 'Bearer ' + token
  }

  return new Promise(function (resolve, reject) {
    wx.request({
      url: baseUrl + options.url,
      method: options.method || 'GET',
      data: options.data,
      header: header,
      success: function (res) {
        const status = res.statusCode
        const body = res.data || {}

        if (status === 401) {
          wx.removeStorageSync('token')
          wx.removeStorageSync('staff')
          wx.showToast({ title: '请重新登录', icon: 'none' })
          setTimeout(function () {
            wx.reLaunch({ url: '/pages/login/login' })
          }, 500)
          reject(body)
          return
        }

        if (status === 200 && body.code === 0) {
          resolve(body.data)
          return
        }

        const msg =
          (body.detail && body.detail.message) ||
          body.message ||
          '请求失败'
        wx.showToast({ title: msg, icon: 'none', duration: 2500 })
        reject(body.detail || body)
      },
      fail: function (err) {
        wx.showToast({ title: '提交失败，请重试', icon: 'none' })
        reject(err)
      }
    })
  })
}

function get(url, data) {
  return request({ url: url, method: 'GET', data: data })
}

function post(url, data) {
  return request({ url: url, method: 'POST', data: data })
}

module.exports = {
  request: request,
  get: get,
  post: post
}
