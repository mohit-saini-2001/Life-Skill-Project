<template>
  <div class="bg-gray-50 min-h-screen flex items-center justify-center p-4">
    <div class="w-full max-w-md bg-white rounded-lg shadow-lg p-8">
      <div class="text-center mb-8">
        <h1 class="font-pacifico text-3xl text-primary mb-2">Life Skills</h1>
        <h2 class="text-2xl font-semibold text-gray-800">
          {{ title }}
        </h2>
      </div>
      <slot />
      <div class="mt-6 text-center">
        <a :href="linkHref" class="inline-flex items-center gap-2 text-blue-600">
          <i :class="linkIcon"></i>
          <span>{{ linkText }}</span>
        </a>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  title: String,
  linkHref: String,
  linkIcon: String,
  linkText: String,
})
</script>
