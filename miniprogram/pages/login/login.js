const { post } = require('../../utils/request.js')

Page({
  data: {
    username: 'service001',
    password: '123456',
    loading: false
  },

  onUsername(e) {
    this.setData({ username: e.detail.value })
  },

  onPassword(e) {
    this.setData({ password: e.detail.value })
  },

  onLogin() {
    if (this.data.loading) return
    const username = this.data.username
    const password = this.data.password
    if (!username || !password) {
      wx.showToast({ title: '请填写账号和密码', icon: 'none' })
      return
    }
    this.setData({ loading: true })
    post('/api/v1/admin/auth/login', { username: username, password: password })
      .then((data) => {
        wx.setStorageSync('token', data.token)
        wx.setStorageSync('staff', data.staff)
        wx.showToast({ title: '登录成功', icon: 'success' })
        setTimeout(function () {
          wx.switchTab({ url: '/pages/home/home' })
        }, 400)
      })
      .catch(function () {})
      .finally(() => {
        this.setData({ loading: false })
      })
  }
})
