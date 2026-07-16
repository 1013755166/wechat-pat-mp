const { get, post } = require('../../utils/request.js')
const { todayStr } = require('../../utils/format.js')

Page({
  data: {
    id: '',
    today: todayStr(),
    nextSequenceNo: 1,
    maxAddCount: 0,
    cards: [],
    submitting: false
  },

  onLoad(query) {
    this.setData({ id: query.id || '' })
    this.loadPrefill()
  },

  loadPrefill() {
    get('/api/v1/admin/bath/registrations/' + this.data.id + '/history/prefill')
      .then((data) => {
        this.setData({
          nextSequenceNo: data.next_sequence_no,
          maxAddCount: data.max_add_count,
          cards: [
            {
              key: Date.now(),
              sequence_no: data.next_sequence_no,
              bath_time: '',
              error: ''
            }
          ]
        })
      })
      .catch(function () {})
  },

  addCard() {
    const cards = this.data.cards
    const maxAddCount = this.data.maxAddCount
    if (cards.length >= maxAddCount) {
      wx.showToast({ title: '补录次数不能超过剩余可用次数', icon: 'none' })
      return
    }
    const lastSeq =
      cards.length > 0
        ? cards[cards.length - 1].sequence_no
        : this.data.nextSequenceNo - 1
    cards.push({
      key: Date.now() + cards.length,
      sequence_no: lastSeq + 1,
      bath_time: '',
      error: ''
    })
    this.setData({ cards: cards })
  },

  removeCard(e) {
    const index = Number(e.currentTarget.dataset.index)
    let cards = this.data.cards.slice()
    if (cards.length <= 1 || index === 0) return
    cards.splice(index, 1)
    const start = this.data.nextSequenceNo
    cards = cards.map(function (c, i) {
      return Object.assign({}, c, { sequence_no: start + i })
    })
    this.setData({ cards: cards })
  },

  onDateChange(e) {
    const index = Number(e.currentTarget.dataset.index)
    const key = 'cards[' + index + '].bath_time'
    const errKey = 'cards[' + index + '].error'
    this.setData({
      [key]: e.detail.value,
      [errKey]: ''
    })
  },

  validate() {
    const cards = this.data.cards.map(function (c) {
      return Object.assign({}, c, {
        error: c.bath_time ? '' : '请选择洗浴时间'
      })
    })
    this.setData({ cards: cards })
    return cards.every(function (c) {
      return !!c.bath_time
    })
  },

  onSubmit() {
    if (this.data.submitting) return
    if (this.data.maxAddCount <= 0) {
      wx.showToast({ title: '洗浴次数已用完', icon: 'none' })
      return
    }
    if (!this.validate()) {
      wx.showToast({ title: '请选择洗浴时间', icon: 'none' })
      return
    }
    this.setData({ submitting: true })
    const records = this.data.cards.map(function (c) {
      return { sequence_no: c.sequence_no, bath_time: c.bath_time }
    })
    post('/api/v1/admin/bath/registrations/' + this.data.id + '/history', {
      records: records
    })
      .then(() => {
        wx.showToast({ title: '登记成功', icon: 'success' })
        setTimeout(function () {
          wx.navigateBack()
        }, 500)
      })
      .catch(function () {})
      .finally(() => {
        this.setData({ submitting: false })
      })
  }
})
