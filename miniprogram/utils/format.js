function maskPhone(phone) {
  if (!phone || phone.length < 7) return phone || ''
  return phone.slice(0, 3) + '****' + phone.slice(-4)
}

function formatNow() {
  const d = new Date()
  const pad = function (n) {
    return String(n).padStart(2, '0')
  }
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

function todayStr() {
  const d = new Date()
  const pad = function (n) {
    return String(n).padStart(2, '0')
  }
  return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate())
}

function isValidPhone(phone) {
  return /^1\d{10}$/.test(phone || '')
}

function petTypeLabel(t) {
  return t === 'cat' ? '猫' : t === 'dog' ? '狗' : t
}

function hairTypeLabel(t) {
  return t === 'long' ? '长毛' : t === 'short' ? '短毛' : t
}

function dogSizeLabel(t) {
  return t === 'large' ? '大型犬' : t === 'small' ? '小型犬' : ''
}

module.exports = {
  maskPhone: maskPhone,
  formatNow: formatNow,
  todayStr: todayStr,
  isValidPhone: isValidPhone,
  petTypeLabel: petTypeLabel,
  hairTypeLabel: hairTypeLabel,
  dogSizeLabel: dogSizeLabel
}
