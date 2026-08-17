<template>
  <header class="bg-white shadow-sm">
    <div class="flex justify-between items-center px-6 py-4">
      <div class="flex items-center gap-4">
        <div class="relative">
          <img :src="profilePicture" alt="Profile" class="w-12 h-12 rounded-full object-cover" />
          <div class="absolute bottom-0 right-0 w-4 h-4 rounded-full bg-green-500 border-2 border-white"></div>
        </div>
        <div>
          <div class="flex items-center gap-2">
            <h1 class="text-lg font-semibold">{{ name }}</h1>
            <span class="px-2 py-0.5 bg-blue-100 text-blue-600 text-xs font-medium rounded-full">{{ role }}</span>
            <div v-if="showLinkControls && role === 'Parent'" class="flex items-center gap-1 ml-2">
              <div v-if="linkedStudents.length === 0">
                <button @click="$emit('open-link-modal')" class="px-3 py-1 bg-blue-500 text-white text-xs rounded hover:bg-blue-600 transition-colors">
                  <i class="ri-link text-xs mr-1"></i>Link
                </button>
              </div>
              <div v-else class="flex items-center gap-1">
                <div class="flex items-center gap-1 bg-green-50 px-2 py-1 rounded border border-green-200">
                  <i class="ri-user-3-line text-green-600 text-xs"></i>
                  <span class="text-green-700 text-xs font-medium">{{ linkedStudents.length }}</span>
                </div>
                  <button @click="$emit('open-unlink-modal')" class="px-2 py-1 bg-red-500 text-white text-xs rounded hover:bg-red-600 transition-colors">
                    <i class="ri-unlink text-xs mr-1"></i>Unlink
                  </button>
              </div>
            </div>
          </div>
          <p class="text-sm text-gray-500">{{ details }}</p>
        </div>
      </div>
      <div class="flex items-center gap-3">
        <ThemeToggle />
        <div @click="$emit('logout')" class="flex items-center gap-1 bg-gray-100 px-3 py-1 rounded-full cursor-pointer hover:bg-gray-200 transition-colors" title="Logout">
          <i class="ri-logout-box-r-line text-gray-600"></i>
        </div>
      </div>
    </div>
  </header>
</template>
<script setup>
import ThemeToggle from './ThemeToggle.vue'
defineProps({
  name: { type: String, default: 'Student' },
  role: { type: String, default: 'Student' },
  details: { type: String, default: '' },
  profilePicture: { type: String, default: '' },
  showLinkControls: { type: Boolean, default: false },
  linkedStudents: { type: Array, default: () => [] }
})
defineEmits(['logout', 'open-link-modal', 'open-unlink-modal'])
</script>
