<template>
  <view class="mine-page">
    <view class="profile">
      <view class="avatar">👤</view>
      <text class="name">{{ staffName }}</text>
    </view>
    <view class="btn-secondary logout" @click="onLogout">退出登录</view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      staffName: '客服'
    }
  },
  onShow() {
    const token = uni.getStorageSync('token')
    if (!token) {
      uni.reLaunch({ url: '/pages/login/login' })
      return
    }
    const staff = uni.getStorageSync('staff')
    if (staff && staff.name) {
      this.staffName = staff.name
    }
  },
  methods: {
    onLogout() {
      uni.showModal({
        title: '提示',
        content: '确定退出登录吗？',
        success: (res) => {
          if (res.confirm) {
            uni.removeStorageSync('token')
            uni.removeStorageSync('staff')
            uni.reLaunch({ url: '/pages/login/login' })
          }
        }
      })
    }
  }
}
</script>

<style scoped>
.mine-page {
  padding: 48rpx 32rpx;
  min-height: 100vh;
  box-sizing: border-box;
}

.profile {
  background: #FFFFFF;
  border-radius: 16rpx;
  padding: 48rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 48rpx;
}

.avatar {
  font-size: 80rpx;
  margin-bottom: 16rpx;
}

.name {
  font-size: 34rpx;
  font-weight: 600;
  color: #333333;
}

.logout {
  margin: 0 32rpx;
}
</style>
