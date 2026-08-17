<template>
  <div class="relative min-h-screen">
    <div class="absolute top-4 right-4 z-10">
      <ThemeToggle></ThemeToggle>
    </div>

    <AuthLayout
      title="Create Account"
      linkHref="/"
      linkIcon="ri-login-box-line"
      linkText="Already have an account? Sign In"
    >
      <form @submit.prevent="handleSubmit" class="space-y-6">
        <div v-for="field in regularFields" :key="field.id" class="space-y-2">
          <label
            :for="field.id"
            class="block text-sm font-medium text-gray-700"
          >{{ field.label }}</label>

          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <i :class="field.icon + ' text-gray-500'"></i>
            </div>

            <select
              v-if="field.type === 'select'"
              v-model="form[field.id]"
              :id="field.id"
              class="w-full pl-10 pr-3 py-2.5 rounded border bg-white border-gray-300 text-gray-900 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-colors"
            >
              <option value="">{{ field.placeholder }}</option>
              <option v-for="opt in field.options" :key="opt.value" :value="opt.value">
                {{ opt.label }}
              </option>
            </select>

            <input
              v-else
              v-model="form[field.id]"
              :type="field.type"
              :id="field.id"
              :placeholder="field.placeholder"
              class="w-full pl-10 pr-3 py-2.5 rounded border bg-white border-gray-300 text-gray-900 placeholder-gray-500 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-colors"
            />
          </div>
        </div>

        <div class="space-y-2">
          <label
            for="password"
            class="block text-sm font-medium text-gray-700"
          >Password</label>

          <div class="relative">
            <div class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none">
              <i class="ri-lock-line text-gray-500"></i>
            </div>
            <input
              :type="showPassword ? 'text' : 'password'"
              id="password"
              v-model="form.password"
              placeholder="Create a password"
              class="w-full pl-10 pr-10 py-2.5 border rounded border-gray-300 bg-white text-gray-900 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none"
            />
            <button
              type="button"
              @click="showPassword = !showPassword"
              class="absolute inset-y-0 right-0 pr-3 flex items-center"
            >
              <i
                :class="[
                  showPassword ? 'ri-eye-off-line' : 'ri-eye-line',
                  'text-gray-400',
                ]"
              ></i>
            </button>
          </div>

          <div class="mt-2 space-y-1">
            <div
              v-for="check in passwordChecksArray"
              :key="check.key"
              class="flex items-center gap-2"
            >
              <div
                :class="check.passed ? 'bg-green-500' : 'bg-gray-300'"
                class="w-3 h-3 flex items-center justify-center rounded-full text-white text-xs"
              >
                <i class="ri-check-line" style="font-size: 8px"></i>
              </div>
              <p class="text-xs text-gray-500">
                {{ check.text }}
              </p>
            </div>
          </div>
        </div>

        <div v-if="form.role === 'student'" class="space-y-2">
            <label
              for="school"
              class="block text-sm font-medium text-gray-700"
            >School Name</label>

            <div class="relative">
              <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                <i class="ri-building-line text-gray-500"></i>
              </div>


              <input
                v-model="form['school']"
                type="text"
                id="school"
                placeholder='Enter your school name'
                class="w-full pl-10 pr-3 py-2.5 rounded border bg-white border-gray-300 text-gray-900 placeholder-gray-500 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-colors"
              />
            </div>

          <label
            for="grade"
            class="block text-sm font-medium text-gray-700"
          >Grade</label>

          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <i class="ri-book-line text-gray-500"></i>
            </div>
            <select
              v-model="form.grade"
              id="grade"
              class="w-full pl-10 pr-3 py-2.5 rounded border bg-white border-gray-300 text-gray-900 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-colors"
            >
              <option value="">Select your grade</option>
              <option v-for="grade in gradeOptions" :key="grade.value" :value="grade.value">
                {{ grade.label }}
              </option>
            </select>
          </div>
        </div>

        <div class="space-y-2">
          <label
            for="DOB"
            class="block text-sm font-medium text-gray-700"
          >Date of Birth</label>

          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <i class="ri-calendar-line text-gray-500"></i>
            </div>
            <input
              type="date"
              id="DOB"
              v-model="form.DOB"
              class="w-full pl-10 pr-3 py-2.5 rounded border bg-white border-gray-300 text-gray-900 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-colors"
            />
          </div>
        </div>

        <div class="space-y-2">
          <label
            for="gender"
            class="block text-sm font-medium text-gray-700"
          >Gender</label>

          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <i class="ri-user-line text-gray-500"></i>
            </div>
            <select
              v-model="form.gender"
              id="gender"
              class="w-full pl-10 pr-3 py-2.5 rounded border bg-white border-gray-300 text-gray-900 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-colors"
            >
              <option value="">Select gender</option>
              <option value="male">Male</option>
              <option value="female">Female</option>
              <option value="other">Other</option>
            </select>
          </div>
        </div>

        <div class="space-y-2">
          <label
            for="mobile"
            class="block text-sm font-medium text-gray-700"
          >Mobile Number</label>

          <div class="flex">
            <div class="relative w-1/4">
              <select
                v-model="form.country_code"
                class="w-full py-2.5 px-2 border rounded-l border-gray-300 bg-white text-gray-900 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none appearance-none"
              >
                <option v-for="code in countryCodes" :key="code" :value="code">{{ code }}</option>
              </select>
              <div class="absolute inset-y-0 right-0 pr-1 flex items-center pointer-events-none">
                <i class="ri-arrow-down-s-line text-gray-400"></i>
              </div>
            </div>
            <input
              type="tel"
              id="mobile"
              v-model="form.mobile"
              placeholder="Enter mobile number"
              class="flex-1 px-3 py-2.5 border border-l-0 rounded-r border-gray-300 bg-white text-gray-900 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none"
            />
          </div>
        </div>

        <div v-if="error" class="text-red-600 text-sm bg-red-50 p-3 rounded border border-red-200">
          {{ error }}
        </div>

        <div v-if="success" class="text-green-600 text-sm bg-green-50 p-3 rounded border border-green-200">
          {{ success }}
        </div>

        <button
          type="submit"
          :disabled="isLoading"
          class="w-full bg-primary text-white py-2.5 px-4 rounded focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none hover:bg-primary/90 transition-colors font-medium flex items-center justify-center"
        >
          <i v-if="isLoading" class="ri-loader-4-line animate-spin mr-2"></i>
          {{ isLoading ? 'Creating Account...' : 'Create Account' }}
        </button>
      </form>
    </AuthLayout>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import AuthLayout from '@/components/AuthLayout.vue'
import ThemeToggle from '../components/ThemeToggle.vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const isLoading = ref(false)
const showPassword = ref(false)
const error = ref('')
const success = ref('')
const router = useRouter()

const form = reactive({
  fname: '',
  lname: '',
  email: '',
  password: '',
  role: '',
  grade: '',
  school: '',
  country_code: '+91',
  mobile: '',
  DOB: '',
  gender: '',
})

const regularFields = [
  {
    id: 'fname',
    label: 'First Name',
    type: 'text',
    placeholder: 'Enter your first name',
    icon: 'ri-user-line',
  },
  {
    id: 'lname',
    label: 'Last Name',
    type: 'text',
    placeholder: 'Enter your last name',
    icon: 'ri-user-line',
  },
  {
    id: 'email',
    label: 'Email',
    type: 'email',
    placeholder: 'Enter email',
    icon: 'ri-mail-line'
  },
  {
    id: 'role',
    label: 'Role',
    type: 'select',
    placeholder: 'Select role',
    icon: 'ri-user-line',
    options: [
      { value: 'student', label: 'Student' },
      { value: 'parent', label: 'Parent' },
    ],
  }
]

const gradeOptions = [
  { value: '6', label: '6th Grade' },
  { value: '7', label: '7th Grade' },
  { value: '8', label: '8th Grade' },
  { value: '9', label: '9th Grade' },
  { value: '10', label: '10th Grade' },
  { value: '11', label: '11th Grade' },
  { value: '12', label: '12th Grade' },
]

const countryCodes = ['+1', '+44', '+91', '+61', '+86']

const passwordChecks = computed(() => ({
  length: form.password.length >= 8,
  mix:
    /[a-zA-Z]/.test(form.password) &&
    (/[0-9]/.test(form.password) || /[^a-zA-Z0-9]/.test(form.password)),
}))

const passwordChecksArray = computed(() => [
  { key: 'length', passed: passwordChecks.value.length, text: 'At least 8 characters' },
  { key: 'mix', passed: passwordChecks.value.mix, text: 'Mix of letters, numbers, and symbols' },
])

const handleSubmit = async () => {
  error.value = ''
  success.value = ''

  const requiredFields = ['fname', 'lname', 'email', 'password', 'role', 'mobile', 'DOB', 'gender', 'country_code']

  if (requiredFields.some((field) => !form[field])) {
    error.value = 'Please fill in all required fields'
    return
  }

  if (form.role === 'student' && !form.grade) {
    error.value = 'Please select your grade'
    return
  }

  if (!passwordChecks.value.length || !passwordChecks.value.mix) {
    error.value = 'Password must be at least 8 characters and contain a mix of letters, numbers, and symbols'
    return
  }

  isLoading.value = true

  try {
    const requestData = {
      fname: form.fname,
      lname: form.lname,
      email: form.email,
      password: form.password,
      role: form.role,
      country_code: form.country_code,
      mobile: form.mobile,
      DOB: form.DOB,
      gender: form.gender,
    }

    if (form.role === 'student') {
      requestData.grade = form.grade
      requestData.school = form.school
    }

    console.log('Sending registration data:', requestData)

    const response = await axios.post('/api/auth/signup', requestData, {
      headers: {
        'Content-Type': 'application/json'
      }
    })

    console.log('Registration successful:', response.data)
    success.value = 'Account created successfully! Please login now.'

    Object.keys(form).forEach((key) => {
      if (key === 'country_code') {
        form[key] = '+91'
      } else {
        form[key] = ''
      }
    })

    setTimeout(() => {
      router.push('/')
    }, 1500)

  } catch (err) {
    console.error('Registration error:', err)

    if (err.response) {
      error.value = err.response.data.message || 'Registration failed. Please try again.'
    } else if (err.request) {
      error.value = 'Network error. Please check your connection and try again.'
    } else {
      error.value = 'An unexpected error occurred. Please try again.'
    }
  } finally {
    isLoading.value = false
  }
}
</script>
