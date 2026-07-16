// app.js
App({
  onLaunch() {
    // 启动时不强制跳转，由各页自行检查登录态
  },
  globalData: {
    // 后端地址：模拟器用 127.0.0.1；真机改成电脑局域网 IP
    baseUrl: 'http://127.0.0.1:8000'
  }
})
