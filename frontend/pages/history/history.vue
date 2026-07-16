<template>
  <view class="history-page">
    <view class="tip">剩余可补录：{{ maxAddCount }} 次</view>

    <view
      class="card"
      v-for="(card, index) in cards"
      :key="card.key"
    >
      <view class="card-header">
        <text class="card-title">卡片 {{ index + 1 }}</text>
        <text v-if="cards.length === 1 || index === 0" class="card-tag">不可删</text>
        <text
          v-else
          class="card-delete"
          @click="removeCard(index)"
        >×</text>
      </view>
      <view class="form-item">
        <view class="form-label">第几次</view>
        <view class="readonly">第 {{ card.sequence_no }} 次</view>
      </view>
      <view class="form-item">
        <view class="form-label"><text class="required">*</text>洗浴时间</view>
        <picker
          mode="date"
          :value="card.bath_time"
          :end="today"
          @change="(e) => onDateChange(index, e)"
        >
          <view class="form-input picker" :class="{ error: card.error }">
            {{ card.bath_time || '请选择日期' }}
          </view>
        </picker>
        <view v-if="card.error" class="form-error">{{ card.error }}</view>
      </view>
    </view>

    <view
      class="add-btn"
      :class="{ disabled: cards.length >= maxAddCount }"
      @click="addCard"
    >
      +
    </view>

    <view class="safe-bottom"></view>
    <view class="footer">
      <view class="btn-primary" :class="{ disabled: submitting }" @click="onSubmit">
        {{ submitting ? '提交中...' : '提 交' }}
      </view>
    </view>
  </view>
</template>

<script>
import { get, post } from '@/utils/request.js'
import { todayStr } from '@/utils/format.js'

export default {
  data() {
    return {
      id: '',
      today: todayStr(),
      nextSequenceNo: 1,
      maxAddCount: 0,
      cards: [],
      submitting: false
    }
  },
  onLoad(query) {
    this.id = query.id || ''
    this.loadPrefill()
  },
  methods: {
    async loadPrefill() {
      try {
        const data = await get(
          `/api/v1/admin/bath/registrations/${this.id}/history/prefill`
        )
        this.nextSequenceNo = data.next_sequence_no
        this.maxAddCount = data.max_add_count
        // 默认 1 张卡片
        this.cards = [
          {
            key: Date.now(),
            sequence_no: this.nextSequenceNo,
            bath_time: '',
            error: ''
          }
        ]
      } catch (e) {
        // toast 已处理
      }
    },
    addCard() {
      if (this.cards.length >= this.maxAddCount) {
        uni.showToast({ title: '补录次数不能超过剩余可用次数', icon: 'none' })
        return
      }
      const lastSeq =
        this.cards.length > 0
          ? this.cards[this.cards.length - 1].sequence_no
          : this.nextSequenceNo - 1
      this.cards.push({
        key: Date.now() + this.cards.length,
        sequence_no: lastSeq + 1,
        bath_time: '',
        error: ''
      })
    },
    removeCard(index) {
      // 至少保留 1 张；首张不可删
      if (this.cards.length <= 1 || index === 0) return
      this.cards.splice(index, 1)
      // 重新连续编号
      this.cards.forEach((c, i) => {
        c.sequence_no = this.nextSequenceNo + i
      })
    },
    onDateChange(index, e) {
      this.cards[index].bath_time = e.detail.value
      this.cards[index].error = ''
    },
    validate() {
      let ok = true
      this.cards.forEach((c) => {
        if (!c.bath_time) {
          c.error = '请选择洗浴时间'
          ok = false
        } else {
          c.error = ''
        }
      })
      return ok
    },
    async onSubmit() {
      if (this.submitting) return
      if (this.maxAddCount <= 0) {
        uni.showToast({ title: '洗浴次数已用完', icon: 'none' })
        return
      }
      if (!this.validate()) {
        uni.showToast({ title: '请选择洗浴时间', icon: 'none' })
        return
      }
      this.submitting = true
      try {
        await post(`/api/v1/admin/bath/registrations/${this.id}/history`, {
          records: this.cards.map((c) => ({
            sequence_no: c.sequence_no,
            bath_time: c.bath_time
          }))
        })
        uni.showToast({ title: '登记成功', icon: 'success' })
        setTimeout(() => {
          uni.navigateBack()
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
.history-page {
  padding: 24rpx 32rpx 160rpx;
  box-sizing: border-box;
}

.tip {
  font-size: 28rpx;
  color: #666666;
  margin-bottom: 24rpx;
}

.card {
  background: #FFFFFF;
  border-radius: 16rpx;
  padding: 24rpx 32rpx;
  margin-bottom: 24rpx;
}

.card-header {
  display: flex;
  align-items: center;
  margin-bottom: 16rpx;
}

.card-title {
  font-size: 28rpx;
  font-weight: 600;
  color: #333333;
  flex: 1;
}

.card-tag {
  font-size: 22rpx;
  color: #999999;
  background: #F0F0F0;
  padding: 4rpx 12rpx;
  border-radius: 8rpx;
}

.card-delete {
  font-size: 40rpx;
  color: #FF3B30;
  padding: 0 8rpx;
  line-height: 1;
}

.readonly {
  background: #F5F5F5;
  border-radius: 8rpx;
  padding: 20rpx 24rpx;
  font-size: 28rpx;
  color: #666666;
}

.picker {
  color: #333;
}

.add-btn {
  width: 96rpx;
  height: 96rpx;
  margin: 16rpx auto 32rpx;
  border: 2rpx dashed #FF9500;
  border-radius: 50%;
  color: #FF9500;
  font-size: 56rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.add-btn.disabled {
  border-color: #CCCCCC;
  color: #CCCCCC;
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
