const { get, post } = require('../../utils/request.js')
const {
  formatNow,
  petTypeLabel,
  hairTypeLabel,
  dogSizeLabel
} = require('../../utils/format.js')

Page({
  data: {
    id: '',
    detail: null,
    petDesc: '',
    nextSeq: 1,
    showConfirm: false,
    confirmTime: '',
    consuming: false
  },

  onLoad(query) {
    this.setData({ id: query.id || '' })
    this.loadDetail()
  },

  onShow() {
    if (this.data.id) {
      this.loadDetail()
    }
  },

  loadDetail() {
    const id = this.data.id
    if (!id) return
    get('/api/v1/admin/bath/registrations/' + id)
      .then((detail) => {
        const parts = [
          detail.pet_name,
          '（' + petTypeLabel(detail.pet_type),
          '·' + detail.breed,
          '·' + hairTypeLabel(detail.hair_type)
        ]
        if (detail.pet_type === 'dog' && detail.dog_size) {
          parts.push('·' + dogSizeLabel(detail.dog_size))
        }
        parts.push('）')
        this.setData({
          detail: detail,
          petDesc: parts.join(''),
          nextSeq: detail.used_count + 1
        })
      })
      .catch(() => {
        this.setData({ detail: null })
      })
  },

  onBath() {
    const detail = this.data.detail
    if (!detail || detail.remaining_count <= 0 || this.data.consuming) {
      if (detail && detail.remaining_count <= 0) {
        wx.showToast({ title: '洗浴次数已用完', icon: 'none' })
      }
      return
    }
    this.setData({
      confirmTime: formatNow(),
      showConfirm: true,
      nextSeq: detail.used_count + 1
    })
  },

  closeConfirm() {
    this.setData({ showConfirm: false })
  },

  noop() {},

  confirmBath() {
    if (this.data.consuming) return
    this.setData({ consuming: true, showConfirm: false })
    post('/api/v1/admin/bath/registrations/' + this.data.id + '/consume', {})
      .then(() => {
        wx.showToast({ title: '登记成功', icon: 'success' })
        this.loadDetail()
      })
      .catch(function () {})
      .finally(() => {
        this.setData({ consuming: false })
      })
  },

  goHistory() {
    wx.navigateTo({ url: '/pages/history/history?id=' + this.data.id })
  }
})
