<script setup lang="ts">
// casdoor处理登录请求后会将code和state作为参数传递给回调页面
import { onMounted } from 'vue'
import { getCurrentInstance } from 'vue'
import serverconfig from '@/serverconfig'

async function login() {
  const instance = getCurrentInstance()
  try {
    const proxy = instance!.proxy as any
    // 调用casdoor sdk实现登录, 后端处理相关登录请求
    const res = await proxy.signin(serverconfig.serverUrl);
    localStorage.setItem('token', res.jwt);
    if (res.status === 'ok') {
      setTimeout(() => {
        window.location.href = '/profile/UserProfileTab'
      }, 500)
    } else {
      // @ts-ignore
      const instance = getCurrentInstance() as ComponentInstance | null;
      function login() {
        const signinUrl = instance?.proxy?.getSigninUrl();
        if (signinUrl) {
          window.location.href = signinUrl;
        } else {
          console.error("Signin URL is not available");
        }
      }
      alert('登录失败')
    }
  } catch (error) {
    console.error('登录错误:', error)
  }
}

onMounted(() => {
  login()
})
</script>