<template>
  <view class="home-page">
    <view class="header">
      <text class="header-title">客服后台</text>
      <text class="header-staff">{{ staffName }}</text>
    </view>

    <view class="menu-list">
      <view class="menu-item" @click="goRegister">
        <view class="menu-left">
          <view class="menu-icon">🛁</view>
          <text class="menu-text">洗浴登记</text>
        </view>
        <text class="menu-arrow">›</text>
      </view>
    </view>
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
    goRegister() {
      uni.navigateTo({ url: '/pages/register/register' })
    }
  }
}
</script>

<style scoped>
.home-page {
  padding: 32rpx;
  min-height: 100vh;
  box-sizing: border-box;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 40rpx;
}

.header-title {
  font-size: 36rpx;
  font-weight: 700;
  color: #333333;
}

.header-staff {
  font-size: 26rpx;
  color: #999999;
}

.menu-list {
  background: #FFFFFF;
  border-radius: 16rpx;
  overflow: hidden;
}

.menu-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 36rpx 32rpx;
}

.menu-left {
  display: flex;
  align-items: center;
}

.menu-icon {
  font-size: 40rpx;
  margin-right: 20rpx;
}

.menu-text {
  font-size: 32rpx;
  color: #333333;
  font-weight: 500;
}

.menu-arrow {
  font-size: 40rpx;
  color: #CCCCCC;
}
</style>
