<!-- ThemeToggle.vue -->
<template>
  <button 
    @click="toggleTheme" 
    class="theme-toggle"
    :class="{ 'theme-toggle--dark': isDark }"
    :title="isDark ? 'Switch to Light Mode' : 'Switch to Dark Mode'"
  >
    <svg v-if="isDark" width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
      <path d="M12 18c-3.3 0-6-2.7-6-6s2.7-6 6-6 6 2.7 6 6-2.7 6-6 6zm0-10c-2.2 0-4 1.8-4 4s1.8 4 4 4 4-1.8 4-4-1.8-4-4-4z"/>
      <path d="M12 2v2m0 16v2M4.22 4.22l1.42 1.42m12.72 12.72l1.42 1.42M2 12h2m16 0h2M4.22 19.78l1.42-1.42M18.36 6.64l1.42-1.42"/>
    </svg>
    <svg v-else width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
      <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>
    </svg>
  </button>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'

const isDark = ref(false)

const props = defineProps({
  inline: {
    type: Boolean,
    default: false
  }
})

onMounted(() => {
  const savedTheme = localStorage.getItem('theme')
  if (savedTheme) {
    isDark.value = savedTheme === 'dark'
  } else {
    isDark.value = window.matchMedia('(prefers-color-scheme: dark)').matches
  }
  applyTheme()
})

watch(isDark, () => {
  applyTheme()
  localStorage.setItem('theme', isDark.value ? 'dark' : 'light')
})

const toggleTheme = () => {
  isDark.value = !isDark.value
}

const applyTheme = () => {
  if (isDark.value) {
    document.body.classList.add('dark-mode')
    document.documentElement.setAttribute('data-theme', 'dark')
  } else {
    document.body.classList.remove('dark-mode')
    document.documentElement.setAttribute('data-theme', 'light')
  }
}

const emit = defineEmits(['theme-changed'])
watch(isDark, (newValue) => {
  emit('theme-changed', { isDark: newValue, theme: newValue ? 'dark' : 'light' })
})
</script>

<style scoped>
.theme-toggle {
  position: static;
  z-index: auto;
  background-color: #6366f1;
  color: white;
  border: none;
  border-radius: 50%;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  flex-shrink: 0; 
}

.theme-toggle:hover {
  background-color: #4f46e5;
  transform: scale(1.05);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.theme-toggle--dark {
  background-color: #6366f1;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

.theme-toggle--dark:hover {
  background-color: #4f46e5;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

@media (max-width: 768px) {
  .theme-toggle {
    width: 36px;
    height: 36px;
  }
}
</style>
