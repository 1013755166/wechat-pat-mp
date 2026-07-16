Component({
  properties: {
    sequenceNo: { type: Number, value: 0 },
    status: { type: String, value: 'unused' },
    displayDate: { type: String, value: '' }
  },
  data: {
    yearText: '',
    dayText: ''
  },
  observers: {
    displayDate: function (displayDate) {
      let yearText = ''
      let dayText = ''
      if (displayDate) {
        const m = displayDate.match(/^(\d{4}年)(.+)$/)
        if (m) {
          yearText = m[1]
          dayText = m[2]
        } else {
          yearText = displayDate.slice(0, 5)
          dayText = displayDate.slice(5)
        }
      }
      this.setData({ yearText: yearText, dayText: dayText })
    }
  }
})
