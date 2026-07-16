<template>
  <view class="customers-page">
    <view v-if="loading" class="empty">加载中...</view>
    <view v-else-if="!list.length" class="empty">暂无客户，请先去「首页」新建登记</view>
    <view v-else class="list">
      <view
        class="card"
        v-for="item in list"
        :key="item.id"
        @click="goDetail(item.id)"
      >
        <view class="row">
          <text class="name">{{ item.owner_name }}</text>
          <text class="phone">{{ item.phone }}</text>
        </view>
        <view class="row sub">
          <text>{{ item.pet_name }}（{{ item.pet_type === 'dog' ? '狗' : '猫' }}·{{ item.breed }}）</text>
        </view>
        <view class="row sub">
          <text>购买 {{ item.total_count }} 次 · 已用 {{ item.used_count }} · 剩余 {{ item.remaining_count }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
import { get } from '@/utils/request.js'

export default {
  data() {
    return {
      list: [],
      loading: false
    }
  },
  onShow() {
    const token = uni.getStorageSync('token')
    if (!token) {
      uni.reLaunch({ url: '/pages/login/login' })
      return
    }
    this.loadList()
  },
  methods: {
    async loadList() {
      this.loading = true
      try {
        const data = await get('/api/v1/admin/bath/registrations')
        this.list = data.list || []
      } catch (e) {
        this.list = []
      } finally {
        this.loading = false
      }
    },
    goDetail(id) {
      uni.navigateTo({ url: `/pages/detail/detail?id=${id}` })
    }
  }
}
</script>

<style scoped>
.customers-page {
  padding: 24rpx 32rpx;
  min-height: 100vh;
  box-sizing: border-box;
}

.empty {
  text-align: center;
  color: #999999;
  padding: 120rpx 0;
  font-size: 28rpx;
}

.card {
  background: #FFFFFF;
  border-radius: 16rpx;
  padding: 28rpx 32rpx;
  margin-bottom: 20rpx;
}

.row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.name {
  font-size: 32rpx;
  font-weight: 600;
  color: #333333;
}

.phone {
  font-size: 26rpx;
  color: #999999;
}

.sub {
  margin-top: 12rpx;
  font-size: 26rpx;
  color: #666666;
}
</style>
