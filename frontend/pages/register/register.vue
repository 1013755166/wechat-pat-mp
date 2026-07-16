<template>
  <view class="register-page">
    <!-- 用户信息 -->
    <view class="section-title">用户信息</view>
    <view class="form-card">
      <view class="form-item">
        <view class="form-label"><text class="required">*</text>主人姓名</view>
        <input
          class="form-input"
          :class="{ error: errors.owner_name }"
          v-model="form.owner_name"
          maxlength="20"
          placeholder="请填写主人姓名"
        />
        <view v-if="errors.owner_name" class="form-error">{{ errors.owner_name }}</view>
      </view>
      <view class="form-item">
        <view class="form-label">微信号</view>
        <input
          class="form-input"
          v-model="form.wechat_id"
          maxlength="50"
          placeholder="选填"
        />
      </view>
      <view class="form-item">
        <view class="form-label"><text class="required">*</text>电话号码</view>
        <input
          class="form-input"
          :class="{ error: errors.phone }"
          v-model="form.phone"
          type="number"
          maxlength="11"
          placeholder="请输入11位手机号"
        />
        <view v-if="errors.phone" class="form-error">{{ errors.phone }}</view>
      </view>
    </view>

    <!-- 宠物信息 -->
    <view class="section-title">宠物信息</view>
    <view class="form-card">
      <view class="form-item">
        <view class="form-label"><text class="required">*</text>宠物名</view>
        <input
          class="form-input"
          :class="{ error: errors.pet_name }"
          v-model="form.pet_name"
          maxlength="20"
          placeholder="请填写宠物名"
        />
        <view v-if="errors.pet_name" class="form-error">{{ errors.pet_name }}</view>
      </view>

      <view class="form-item">
        <view class="form-label"><text class="required">*</text>猫/狗</view>
        <radio-group class="radio-group" @change="onPetTypeChange">
          <label class="radio-item">
            <radio value="cat" :checked="form.pet_type === 'cat'" color="#FF9500" />
            <text>猫</text>
          </label>
          <label class="radio-item">
            <radio value="dog" :checked="form.pet_type === 'dog'" color="#FF9500" />
            <text>狗</text>
          </label>
        </radio-group>
      </view>

      <view class="form-item">
        <view class="form-label"><text class="required">*</text>品种</view>
        <picker
          mode="selector"
          :range="breedNames"
          :value="breedIndex"
          @change="onBreedChange"
        >
          <view class="form-input picker" :class="{ error: errors.breed }">
            {{ form.breed || '请选择品种' }}
          </view>
        </picker>
        <view v-if="errors.breed" class="form-error">{{ errors.breed }}</view>
      </view>

      <view class="form-item">
        <view class="form-label"><text class="required">*</text>长毛/短毛</view>
        <radio-group class="radio-group" @change="onHairTypeChange">
          <label class="radio-item">
            <radio value="long" :checked="form.hair_type === 'long'" color="#FF9500" />
            <text>长毛</text>
          </label>
          <label class="radio-item">
            <radio value="short" :checked="form.hair_type === 'short'" color="#FF9500" />
            <text>短毛</text>
          </label>
        </radio-group>
      </view>

      <view class="form-item" v-if="form.pet_type === 'dog'">
        <view class="form-label"><text class="required">*</text>是否是大型犬</view>
        <radio-group class="radio-group" @change="onDogSizeChange">
          <label class="radio-item">
            <radio value="large" :checked="form.dog_size === 'large'" color="#FF9500" />
            <text>是</text>
          </label>
          <label class="radio-item">
            <radio value="small" :checked="form.dog_size === 'small'" color="#FF9500" />
            <text>否</text>
          </label>
        </radio-group>
        <view v-if="errors.dog_size" class="form-error">{{ errors.dog_size }}</view>
      </view>
    </view>

    <!-- 购买信息 -->
    <view class="section-title">购买信息</view>
    <view class="form-card">
      <view class="form-item">
        <view class="form-label"><text class="required">*</text>购买次数</view>
        <view class="count-row">
          <input
            class="form-input count-input"
            :class="{ error: errors.total_count }"
            v-model="form.total_count"
            type="number"
            placeholder="如 12"
          />
          <text class="count-unit">次</text>
        </view>
        <view v-if="errors.total_count" class="form-error">{{ errors.total_count }}</view>
      </view>
      <view class="form-item">
        <view class="form-label">备注</view>
        <textarea
          class="form-input textarea"
          v-model="form.remark"
          maxlength="200"
          placeholder="选填，最多200字"
        />
      </view>
    </view>

    <view class="safe-bottom"></view>
    <view class="footer">
      <view class="btn-primary" :class="{ disabled: submitting }" @click="onSubmit">
        {{ submitting ? '提交中...' : '登 记' }}
      </view>
    </view>
  </view>
</template>

<script>
import { get, post } from '@/utils/request.js'
import { isValidPhone } from '@/utils/format.js'

export default {
  data() {
    return {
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
      breedIndex: 0,
      errors: {},
      submitting: false,
      dirty: false
    }
  },
  computed: {
    breedNames() {
      return this.breeds.map((b) => b.name)
    }
  },
  watch: {
    form: {
      deep: true,
      handler() {
        this.dirty = true
      }
    }
  },
  onLoad() {
    this.loadBreeds()
  },
  onBackPress() {
    if (this.dirty && !this.submitting) {
      uni.showModal({
        title: '提示',
        content: '有未保存的内容，确定离开吗？',
        success: (res) => {
          if (res.confirm) {
            this.dirty = false
            uni.navigateBack()
          }
        }
      })
      return true
    }
    return false
  },
  methods: {
    async loadBreeds() {
      try {
        const data = await get('/api/v1/admin/pet/breeds', {
          pet_type: this.form.pet_type
        })
        this.breeds = data.list || []
        this.form.breed = ''
        this.breedIndex = 0
      } catch (e) {
        this.breeds = []
      }
    },
    onPetTypeChange(e) {
      this.form.pet_type = e.detail.value
      if (this.form.pet_type === 'cat') {
        this.form.dog_size = null
      } else if (!this.form.dog_size) {
        this.form.dog_size = 'large'
      }
      this.loadBreeds()
    },
    onHairTypeChange(e) {
      this.form.hair_type = e.detail.value
    },
    onDogSizeChange(e) {
      this.form.dog_size = e.detail.value
    },
    onBreedChange(e) {
      const idx = Number(e.detail.value)
      this.breedIndex = idx
      this.form.breed = this.breeds[idx] ? this.breeds[idx].name : ''
    },
    validate() {
      const errors = {}
      if (!this.form.owner_name.trim()) {
        errors.owner_name = '请填写主人姓名'
      }
      if (!this.form.phone) {
        errors.phone = '请填写电话号码'
      } else if (!isValidPhone(this.form.phone)) {
        errors.phone = '请输入正确的11位手机号'
      }
      if (!this.form.pet_name.trim()) {
        errors.pet_name = '请填写宠物名'
      }
      if (!this.form.breed) {
        errors.breed = '请选择品种'
      }
      if (this.form.pet_type === 'dog' && !this.form.dog_size) {
        errors.dog_size = '请选择是否大型犬'
      }
      const count = Number(this.form.total_count)
      if (!this.form.total_count || !Number.isInteger(count) || count < 1 || count > 99) {
        errors.total_count = '购买次数须为 1~99 的整数'
      }
      this.errors = errors
      return Object.keys(errors).length === 0
    },
    async onSubmit() {
      if (this.submitting) return
      if (!this.validate()) {
        uni.showToast({ title: '请完善必填信息', icon: 'none' })
        return
      }
      this.submitting = true
      try {
        const payload = {
          owner_name: this.form.owner_name.trim(),
          wechat_id: this.form.wechat_id || null,
          phone: this.form.phone,
          pet_name: this.form.pet_name.trim(),
          pet_type: this.form.pet_type,
          breed: this.form.breed,
          hair_type: this.form.hair_type,
          dog_size: this.form.pet_type === 'dog' ? this.form.dog_size : null,
          total_count: Number(this.form.total_count),
          remark: this.form.remark || null
        }
        const data = await post('/api/v1/admin/bath/registrations', payload)
        this.dirty = false
        uni.showToast({ title: '登记成功', icon: 'success' })
        setTimeout(() => {
          uni.redirectTo({ url: `/pages/detail/detail?id=${data.id}` })
        }, 500)
      } catch (e) {
        // toast 已处理
      } finally {
        this.submitting = false
      }
    }
  }
}
</script>

<style scoped>
.register-page {
  padding: 24rpx 32rpx 160rpx;
  box-sizing: border-box;
}

.radio-group {
  display: flex;
  gap: 48rpx;
}

.radio-item {
  display: flex;
  align-items: center;
  gap: 8rpx;
  font-size: 28rpx;
}

.picker {
  color: #333333;
}

.count-row {
  display: flex;
  align-items: center;
  gap: 16rpx;
}

.count-input {
  flex: 1;
}

.count-unit {
  font-size: 28rpx;
  color: #666666;
}

.textarea {
  width: 100%;
  min-height: 140rpx;
  box-sizing: border-box;
}

.footer {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  padding: 20rpx 32rpx calc(20rpx + env(safe-area-inset-bottom));
  background: #FFFFFF;
  box-shadow: 0 -4rpx 16rpx rgba(0, 0, 0, 0.04);
}
</style>
