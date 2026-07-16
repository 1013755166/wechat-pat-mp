<template>
  <view class="detail-page" v-if="detail">
    <!-- 信息卡片 -->
    <view class="info-card">
      <view class="info-row">
        <text>主人：{{ detail.owner_name }}</text>
        <text>电话：{{ detail.phone }}</text>
      </view>
      <view class="info-row">
        <text>微信：{{ detail.wechat_id || '-' }}</text>
        <text>宠物：{{ petDesc }}</text>
      </view>
      <view class="info-row counts">
        <text>购买：{{ detail.total_count }} 次</text>
        <text>已用：{{ detail.used_count }} 次</text>
        <text>剩余：{{ detail.remaining_count }} 次</text>
      </view>
      <view class="info-row" v-if="detail.remark">
        <text>备注：{{ detail.remark }}</text>
      </view>
    </view>

    <!-- 徽章区域：一行 4 个 -->
    <view class="section-title">洗浴进度</view>
    <view class="badge-grid">
      <view
        class="badge-cell"
        v-for="badge in detail.badges"
        :key="badge.sequence_no"
      >
        <bath-badge
          :sequence-no="badge.sequence_no"
          :status="badge.status"
          :display-date="badge.display_date || ''"
        />
      </view>
    </view>

    <view v-if="detail.remaining_count <= 0" class="exhausted-tip">
      ℹ 洗浴次数已用完
    </view>

    <view class="safe-bottom"></view>

    <!-- 底部操作 -->
    <view class="footer">
      <view
        class="btn-primary half"
        :class="{ disabled: detail.remaining_count <= 0 || consuming }"
        @click="onBath"
      >
        洗 浴
      </view>
      <view class="btn-secondary half" @click="goHistory">以往记录登记</view>
    </view>

    <!-- 二次确认弹窗 -->
    <view class="mask" v-if="showConfirm" @click="showConfirm = false">
      <view class="dialog" @click.stop>
        <view class="dialog-title">确认洗浴登记</view>
        <view class="dialog-body">
          <view>主人：{{ detail.owner_name }}</view>
          <view>宠物：{{ detail.pet_name }}</view>
          <view>本次：第 {{ detail.used_count + 1 }} 次</view>
          <view>时间：{{ confirmTime }}</view>
        </view>
        <view class="dialog-actions">
          <view class="btn-secondary half" @click="showConfirm = false">取消</view>
          <view class="btn-primary half" @click="confirmBath">确认</view>
        </view>
      </view>
    </view>
  </view>
  <view v-else class="loading">加载中...</view>
</template>

<script>
import { get, post } from '@/utils/request.js'
import { formatNow, petTypeLabel, hairTypeLabel, dogSizeLabel } from '@/utils/format.js'
import BathBadge from '@/components/bath-badge/bath-badge.vue'

export default {
  components: { BathBadge },
  data() {
    return {
      id: '',
      detail: null,
      showConfirm: false,
      confirmTime: '',
      consuming: false
    }
  },
  computed: {
    petDesc() {
      if (!this.detail) return ''
      const parts = [
        this.detail.pet_name,
        '（' + petTypeLabel(this.detail.pet_type),
        '·' + this.detail.breed,
        '·' + hairTypeLabel(this.detail.hair_type)
      ]
      if (this.detail.pet_type === 'dog' && this.detail.dog_size) {
        parts.push('·' + dogSizeLabel(this.detail.dog_size))
      }
      parts.push('）')
      return parts.join('')
    }
  },
  onLoad(query) {
    this.id = query.id || ''
    this.loadDetail()
  },
  onShow() {
    if (this.id && this.detail) {
      this.loadDetail()
    }
  },
  methods: {
    async loadDetail() {
      if (!this.id) return
      try {
        this.detail = await get(`/api/v1/admin/bath/registrations/${this.id}`)
      } catch (e) {
        this.detail = null
      }
    },
    onBath() {
      if (!this.detail || this.detail.remaining_count <= 0 || this.consuming) {
        if (this.detail && this.detail.remaining_count <= 0) {
          uni.showToast({ title: '洗浴次数已用完', icon: 'none' })
        }
        return
      }
      this.confirmTime = formatNow()
      this.showConfirm = true
    },
    async confirmBath() {
      if (this.consuming) return
      this.consuming = true
      this.showConfirm = false
      try {
        await post(`/api/v1/admin/bath/registrations/${this.id}/consume`, {})
        uni.showToast({ title: '登记成功', icon: 'success' })
        await this.loadDetail()
      } catch (e) {
        // toast 已处理
      } finally {
        this.consuming = false
      }
    },
    goHistory() {
      uni.navigateTo({ url: `/pages/history/history?id=${this.id}` })
    }
  }
}
</script>

<style scoped>
.detail-page {
  padding: 24rpx 32rpx 160rpx;
  box-sizing: border-box;
}

.loading {
  text-align: center;
  color: #999;
  padding: 120rpx 0;
}

.info-card {
  background: #FFFFFF;
  border-radius: 16rpx;
  padding: 28rpx 32rpx;
  margin-bottom: 24rpx;
}

.info-row {
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12rpx;
  font-size: 26rpx;
  color: #333333;
  margin-bottom: 16rpx;
  line-height: 1.5;
}

.info-row:last-child {
  margin-bottom: 0;
}

.info-row.counts {
  color: #666666;
}

.badge-grid {
  display: flex;
  flex-wrap: wrap;
  margin: 0 -8rpx;
}

.badge-cell {
  width: 25%;
  padding: 8rpx;
  box-sizing: border-box;
}

.exhausted-tip {
  margin-top: 24rpx;
  text-align: center;
  color: #999999;
  font-size: 26rpx;
}

.footer {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  gap: 20rpx;
  padding: 20rpx 32rpx calc(20rpx + env(safe-area-inset-bottom));
  background: #FFFFFF;
  box-shadow: 0 -4rpx 16rpx rgba(0, 0, 0, 0.04);
}

.half {
  flex: 1;
}

.mask {
  position: fixed;
  left: 0;
  right: 0;
  top: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 100;
}

.dialog {
  width: 560rpx;
  background: #FFFFFF;
  border-radius: 20rpx;
  overflow: hidden;
}

.dialog-title {
  text-align: center;
  font-size: 32rpx;
  font-weight: 600;
  padding: 32rpx 32rpx 16rpx;
}

.dialog-body {
  padding: 16rpx 40rpx 32rpx;
  font-size: 28rpx;
  color: #333333;
  line-height: 2;
}

.dialog-actions {
  display: flex;
  gap: 20rpx;
  padding: 0 32rpx 32rpx;
}
</style>
