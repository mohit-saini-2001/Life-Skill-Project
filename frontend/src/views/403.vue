<template>
  <div class="error-page" :class="{ 'fade-out': countdown <= 0 }">
    <div class="error-content">
      <h1>403</h1>
      <p>Forbidden</p>
      <p class="description">You don't have permission to access this resource.</p>
      <p class="countdown">Redirecting in {{ countdown }} seconds</p>
    </div>
  </div>
</template>

<script>
import { useUserStore } from '@/stores/userStore'

export default {
  data: () => ({ countdown: 5 }),
  setup() {
    const userStore = useUserStore()
    return { userStore }
  },
  mounted() {
    const timer = setInterval(() => {
      if (--this.countdown <= 0) {
        clearInterval(timer)
        this.handleRedirect()
      }
    }, 1000)
  },
  methods: {
    handleRedirect() {
      if (!this.userStore.isAuthenticated) {
        this.$router.push('/')
      } else if (this.userStore.isStudent) {
        this.$router.push('/dashboard/student')
      } else if (this.userStore.isParent) {
        this.$router.push('/dashboard/parent')
      }
    }
  }
}
</script>

<style scoped>
.error-page { min-height: 100vh; background: white; display: flex; align-items: center; justify-content: center; font-family: monospace; transition: all 0.4s ease; }
.error-content { text-align: center; }
.error-content h1 { font-size: 4rem; font-weight: normal; margin-bottom: 1rem; color: #333; }
.error-content p { font-size: 1.25rem; color: #666; margin-bottom: 0.5rem; }
.description { font-size: 0.875rem !important; color: #999 !important; }
.countdown { font-size: 1rem !important; color: #666 !important; margin-top: 1rem; }
.fade-out { opacity: 0; transform: translateY(-20px); }
</style>
