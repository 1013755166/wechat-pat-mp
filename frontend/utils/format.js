/**
 * 手机号脱敏：138****8000
 * （详情接口后端已脱敏，此函数供列表等前端自行脱敏场景使用）
 */
export function maskPhone(phone) {
  if (!phone || phone.length < 7) return phone || ''
  return phone.slice(0, 3) + '****' + phone.slice(-4)
}

/**
 * 格式化当前时间为 YYYY-MM-DD HH:mm
 */
export function formatNow() {
  const d = new Date()
  const pad = (n) => String(n).padStart(2, '0')
  return (
    d.getFullYear() +
    '-' +
    pad(d.getMonth() + 1) +
    '-' +
    pad(d.getDate()) +
    ' ' +
    pad(d.getHours()) +
    ':' +
    pad(d.getMinutes())
  )
}

/**
 * 今天的日期字符串 YYYY-MM-DD（补录日期上限）
 */
export function todayStr() {
  const d = new Date()
  const pad = (n) => String(n).padStart(2, '0')
  return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate())
}

/**
 * 校验大陆 11 位手机号
 */
export function isValidPhone(phone) {
  return /^1\d{10}$/.test(phone || '')
}

/**
 * 宠物类型、毛发、体型文案
 */
export function petTypeLabel(t) {
  return t === 'cat' ? '猫' : t === 'dog' ? '狗' : t
}

export function hairTypeLabel(t) {
  return t === 'long' ? '长毛' : t === 'short' ? '短毛' : t
}

export function dogSizeLabel(t) {
  return t === 'large' ? '大型犬' : t === 'small' ? '小型犬' : ''
}
