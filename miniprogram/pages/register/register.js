const { get, post } = require('../../utils/request.js')
const { isValidPhone } = require('../../utils/format.js')

Page({
  data: {
    form: {
      owner_name: '',
      wechat_id: '',
      phone: '',
      pet_name: '',
      pet_type: 'dog',
      breed: '',
      hair_type: 'long',
      dog_size: 'large',
      total_count: '12',
      remark: ''
    },
    breeds: [],
    breedNames: [],
    breedIndex: 0,
    errors: {},
    submitting: false
  },

  onLoad() {
    this.loadBreeds()
  },

  onInput(e) {
    const field = e.currentTarget.dataset.field
    this.setData({ ['form.' + field]: e.detail.value })
  },

  loadBreeds() {
    const petType = this.data.form.pet_type
    get('/api/v1/admin/pet/breeds', { pet_type: petType })
      .then((data) => {
        const breeds = data.list || []
        this.setData({
          breeds: breeds,
          breedNames: breeds.map(function (b) { return b.name }),
          'form.breed': '',
          breedIndex: 0
        })
      })
      .catch(function () {
        /* ignore */
      })
  },

  onPetTypeChange(e) {
    const petType = e.detail.value
    const updates = { 'form.pet_type': petType }
    if (petType === 'cat') {
      updates['form.dog_size'] = null
    } else if (!this.data.form.dog_size) {
      updates['form.dog_size'] = 'large'
    }
    this.setData(updates)
    this.loadBreeds()
  },

  onHairTypeChange(e) {
    this.setData({ 'form.hair_type': e.detail.value })
  },

  onDogSizeChange(e) {
    this.setData({ 'form.dog_size': e.detail.value })
  },

  onBreedChange(e) {
    const idx = Number(e.detail.value)
    const breeds = this.data.breeds
    this.setData({
      breedIndex: idx,
      'form.breed': breeds[idx] ? breeds[idx].name : ''
    })
  },

  validate() {
    const form = this.data.form
    const errors = {}
    if (!String(form.owner_name || '').trim()) errors.owner_name = '请填写主人姓名'
    if (!form.phone) {
      errors.phone = '请填写电话号码'
    } else if (!isValidPhone(form.phone)) {
      errors.phone = '请输入正确的11位手机号'
    }
    if (!String(form.pet_name || '').trim()) errors.pet_name = '请填写宠物名'
    if (!form.breed) errors.breed = '请选择品种'
    if (form.pet_type === 'dog' && !form.dog_size) errors.dog_size = '请选择是否大型犬'
    const count = Number(form.total_count)
    if (!form.total_count || !Number.isInteger(count) || count < 1 || count > 99) {
      errors.total_count = '购买次数须为 1~99 的整数'
    }
    this.setData({ errors: errors })
    return Object.keys(errors).length === 0
  },

  onSubmit() {
    if (this.data.submitting) return
    if (!this.validate()) {
      wx.showToast({ title: '请完善必填信息', icon: 'none' })
      return
    }
    const form = this.data.form
    this.setData({ submitting: true })
    post('/api/v1/admin/bath/registrations', {
      owner_name: String(form.owner_name).trim(),
      wechat_id: form.wechat_id || null,
      phone: form.phone,
      pet_name: String(form.pet_name).trim(),
      pet_type: form.pet_type,
      breed: form.breed,
      hair_type: form.hair_type,
      dog_size: form.pet_type === 'dog' ? form.dog_size : null,
      total_count: Number(form.total_count),
      remark: form.remark || null
    })
      .then((data) => {
        wx.showToast({ title: '登记成功', icon: 'success' })
        setTimeout(function () {
          wx.redirectTo({ url: '/pages/detail/detail?id=' + data.id })
        }, 500)
      })
      .catch(function () {})
      .finally(() => {
        this.setData({ submitting: false })
      })
  }
})
