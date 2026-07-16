Page({
  data: {
    staffName: '客服',
    staffInitial: '客'
  },

  onShow() {
    const token = wx.getStorageSync('token')
    if (!token) {
      wx.reLaunch({ url: '/pages/login/login' })
      return
    }
    const staff = wx.getStorageSync('staff')
    if (staff && staff.name) {
      this.setData({
        staffName: staff.name,
        staffInitial: String(staff.name).slice(0, 1)
      })
    }
  },

  onLogout() {
    wx.showModal({
      title: '提示',
      content: '确定退出登录吗？',
      confirmColor: '#FF7A45',
      success: function (res) {
        if (res.confirm) {
          wx.removeStorageSync('token')
          wx.removeStorageSync('staff')
          wx.reLaunch({ url: '/pages/login/login' })
        }
      }
    })
  }
})
