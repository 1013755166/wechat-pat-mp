<script>
export default {
  onLaunch() {
    // 启动时检查登录态
    const token = uni.getStorageSync('token')
    if (!token) {
      // 未登录，确保落在登录页
      const pages = getCurrentPages()
      if (!pages.length || pages[0].route !== 'pages/login/login') {
        // onLaunch 时页面可能尚未就绪，延迟跳转
        setTimeout(() => {
          uni.reLaunch({ url: '/pages/login/login' })
        }, 0)
      }
    }
  }
}
</script>

<style>
/* 全局样式 */
page {
  background-color: #F5F5F5;
  color: #333333;
  font-size: 28rpx;
  box-sizing: border-box;
}

.btn-primary {
  background-color: #FF9500;
  color: #FFFFFF;
  border-radius: 12rpx;
  text-align: center;
  font-size: 32rpx;
  font-weight: 600;
  height: 88rpx;
  line-height: 88rpx;
}

.btn-primary.disabled {
  background-color: #CCCCCC;
  color: #FFFFFF;
}

.btn-secondary {
  background-color: #FFFFFF;
  color: #333333;
  border: 2rpx solid #EEEEEE;
  border-radius: 12rpx;
  text-align: center;
  font-size: 32rpx;
  height: 88rpx;
  line-height: 88rpx;
}

.section-title {
  font-size: 30rpx;
  font-weight: 600;
  color: #333333;
  padding: 24rpx 0 16rpx;
  border-left: 6rpx solid #FF9500;
  padding-left: 16rpx;
  margin-left: 0;
}

.form-card {
  background: #FFFFFF;
  border-radius: 16rpx;
  padding: 24rpx 32rpx;
  margin-bottom: 24rpx;
}

.form-item {
  margin-bottom: 28rpx;
}

.form-label {
  font-size: 28rpx;
  color: #333333;
  margin-bottom: 12rpx;
}

.form-label .required {
  color: #FF3B30;
  margin-right: 4rpx;
}

.form-input {
  border: 2rpx solid #EEEEEE;
  border-radius: 8rpx;
  padding: 20rpx 24rpx;
  font-size: 28rpx;
  background: #FAFAFA;
}

.form-input.error {
  border-color: #FF3B30;
}

.form-error {
  color: #FF3B30;
  font-size: 24rpx;
  margin-top: 8rpx;
}

.safe-bottom {
  height: 120rpx;
}
</style>
