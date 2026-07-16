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

  goRegister() {
    wx.navigateTo({ url: '/pages/register/register' })
  }
})
