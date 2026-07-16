<template>
  <view class="login-page">
    <view class="brand">
      <text class="brand-title">狗狗洗浴卡</text>
      <text class="brand-sub">客服后台</text>
    </view>

    <view class="form-card">
      <view class="form-item">
        <view class="form-label">账号</view>
        <input
          class="form-input"
          v-model="username"
          placeholder="请输入账号"
          maxlength="50"
        />
      </view>
      <view class="form-item">
        <view class="form-label">密码</view>
        <input
          class="form-input"
          v-model="password"
          password
          placeholder="请输入密码"
          maxlength="50"
        />
      </view>
      <view class="btn-primary" :class="{ disabled: loading }" @click="onLogin">
        {{ loading ? '登录中...' : '登 录' }}
      </view>
      <view class="hint">测试账号：service001 / 123456</view>
    </view>
  </view>
</template>

<script>
import { post } from '@/utils/request.js'

export default {
  data() {
    return {
      username: 'service001',
      password: '123456',
      loading: false
    }
  },
  methods: {
    async onLogin() {
      if (this.loading) return
      if (!this.username || !this.password) {
        uni.showToast({ title: '请填写账号和密码', icon: 'none' })
        return
      }
      this.loading = true
      try {
        const data = await post('/api/v1/admin/auth/login', {
          username: this.username,
          password: this.password
        })
        uni.setStorageSync('token', data.token)
        uni.setStorageSync('staff', data.staff)
        uni.showToast({ title: '登录成功', icon: 'success' })
        setTimeout(() => {
          uni.switchTab({ url: '/pages/home/home' })
        }, 400)
      } catch (e) {
        // toast 已在 request 中处理
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  padding: 160rpx 48rpx 48rpx;
  background: linear-gradient(180deg, #FFF5E6 0%, #F5F5F5 40%);
  box-sizing: border-box;
}

.brand {
  text-align: center;
  margin-bottom: 80rpx;
}

.brand-title {
  display: block;
  font-size: 52rpx;
  font-weight: 700;
  color: #FF9500;
  letter-spacing: 4rpx;
}

.brand-sub {
  display: block;
  margin-top: 16rpx;
  font-size: 28rpx;
  color: #999999;
}

.hint {
  margin-top: 32rpx;
  text-align: center;
  font-size: 24rpx;
  color: #999999;
}
</style>
