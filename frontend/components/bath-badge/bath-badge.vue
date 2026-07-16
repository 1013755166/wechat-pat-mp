<template>
  <view class="badge" :class="{ used: status === 'used' }">
    <text class="seq">{{ sequenceNo }}</text>
    <view v-if="status === 'used'" class="date-wrap">
      <text class="date-line">{{ yearText }}</text>
      <text class="date-line">{{ dayText }}</text>
    </view>
    <text v-else class="unused-tip">未使用</text>
  </view>
</template>

<script>
export default {
  name: 'BathBadge',
  props: {
    sequenceNo: { type: Number, required: true },
    status: { type: String, default: 'unused' },
    displayDate: { type: String, default: '' }
  },
  computed: {
    // displayDate 形如「2026年07月01日」→ 拆成两行
    yearText() {
      if (!this.displayDate) return ''
      const m = this.displayDate.match(/^(\d{4}年)/)
      return m ? m[1] : this.displayDate.slice(0, 5)
    },
    dayText() {
      if (!this.displayDate) return ''
      const m = this.displayDate.match(/年(.+)$/)
      return m ? m[1] : ''
    }
  }
}
</script>

<style scoped>
.badge {
  width: 100%;
  aspect-ratio: 1 / 1.05;
  background: #E5E5E5;
  border-radius: 16rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  padding: 8rpx;
}

.badge.used {
  background: #FF9500;
}

.seq {
  font-size: 28rpx;
  font-weight: 700;
  color: #999999;
  line-height: 1.2;
}

.badge.used .seq {
  color: #FFFFFF;
}

.date-wrap {
  margin-top: 6rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.date-line {
  font-size: 18rpx;
  color: #FFFFFF;
  line-height: 1.3;
  text-align: center;
}

.unused-tip {
  margin-top: 6rpx;
  font-size: 20rpx;
  color: #999999;
}
</style>
