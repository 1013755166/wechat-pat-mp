const { get } = require('../../utils/request.js')

Page({
  data: {
    list: [],
    loading: false
  },

  onShow() {
    const token = wx.getStorageSync('token')
    if (!token) {
      wx.reLaunch({ url: '/pages/login/login' })
      return
    }
    this.loadList()
  },

  loadList() {
    this.setData({ loading: true })
    get('/api/v1/admin/bath/registrations')
      .then((data) => {
        this.setData({ list: data.list || [] })
      })
      .catch(() => {
        this.setData({ list: [] })
      })
      .finally(() => {
        this.setData({ loading: false })
      })
  },

  goDetail(e) {
    const id = e.currentTarget.dataset.id
    wx.navigateTo({ url: '/pages/detail/detail?id=' + id })
  }
})
