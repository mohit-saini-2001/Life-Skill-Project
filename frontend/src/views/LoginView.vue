<template>
  <div class="relative min-h-screen">
    <div class="absolute top-4 right-4 z-10">
      <ThemeToggle></ThemeToggle>
    </div>
    <AuthLayout
      title="Login"
      linkHref="/register"
      linkIcon="ri-user-add-line"
      linkText="Create new account"
    >
      <form @submit.prevent="handleSubmit" class="space-y-6">
        <div v-for="field in fields" :key="field.id" class="space-y-2">
          <label
            :for="field.id"
            class="block text-sm font-medium text-gray-700"
          >
            {{ field.label }}
          </label>
          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <i :class="field.icon + ' text-gray-500'"></i>
            </div>
            <input
              v-model="form[field.id]"
              :type="field.type"
              :id="field.id"
              :placeholder="field.placeholder"
              class="form-input form-input-light"
            />
          </div>
        </div>
        <div v-if="userStore.error" class="text-red-600 text-sm">
          {{ userStore.error }}
        </div>
        <button
          type="submit"
          class="btn-primary"
          :disabled="userStore.isLoading"
        >
          {{ userStore.isLoading ? 'Logging in...' : 'Login' }}
        </button>
      </form>
    </AuthLayout>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import AuthLayout from '../components/AuthLayout.vue'
import ThemeToggle from '../components/ThemeToggle.vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/userStore'

const router = useRouter()
const userStore = useUserStore()

const form = reactive({
  email: '',
  password: ''
})

const fields = [
  {
    id: 'email',
    label: 'Email',
    type: 'email',
    placeholder: 'Enter email',
    icon: 'ri-mail-line',
  },
  {
    id: 'password',
    label: 'Password',
    type: 'password',
    placeholder: 'Enter password',
    icon: 'ri-lock-line',
  }
]

const handleSubmit = async () => {
  if (!form.email || !form.password) {
    return
  }

  const result = await userStore.login(form.email, form.password)

  if (result.success) {
    router.push(result.redirectPath)
  }
}
</script>
