<template>
  <div class="min-h-screen flex flex-col font-poppins bg-gray-50">
    <header class="bg-white shadow-sm">
      <div class="flex justify-between items-center px-6 py-4 max-w-7xl mx-auto">
        <div class="flex items-center gap-3">
          <router-link
            :to="`/lesson/${courseType}`"
            class="w-10 h-10 rounded-full bg-gray-100 flex items-center justify-center"
          >
            <i class="ri-arrow-left-s-line text-gray-700"></i>
          </router-link>
          <div>
            <h1 class="text-lg font-semibold text-gray-800">{{ currentLesson?.title }}</h1>
            <div class="flex items-center">
              <div class="w-full max-w-[120px] h-2 bg-gray-200 rounded-full overflow-hidden mr-2">
                <div
                  class="h-full bg-primary rounded-full transition-all duration-300"
                  :style="{ width: `${currentLesson?.progress || 0}%` }"
                ></div>
              </div>
              <span class="text-xs text-gray-500">{{ currentLesson?.progress || 0 }}% Complete</span>
            </div>
          </div>
        </div>
        <div class="flex items-center gap-2">
          <span class="text-sm text-gray-500">{{ currentLesson?.duration }} min</span>
        </div>
      </div>
    </header>

    <main class="flex-1 px-6 py-6 max-w-7xl mx-auto w-full">
      <div class="grid grid-cols-1 xl:grid-cols-3 gap-6">
        <div class="xl:col-span-2">
          <div class="bg-white rounded-lg shadow-sm overflow-hidden mb-6">
            <div class="aspect-video bg-black relative">
              <iframe
                v-if="currentLesson?.videoUrl"
                :src="getEmbedUrl(currentLesson.videoUrl)"
                class="w-full h-full"
                frameborder="0"
                allowfullscreen
                @load="handleVideoLoad"
              ></iframe>
              <div v-else class="flex items-center justify-center h-full">
                <div class="text-center text-gray-400">
                  <i class="ri-play-circle-line text-6xl mb-4"></i>
                  <p>Video not available</p>
                </div>
              </div>
            </div>
            <div class="p-6">
              <div class="flex items-center justify-between mb-4">
                <div>
                  <h2 class="text-xl font-semibold text-gray-900 mb-1">{{ currentLesson?.title }}</h2>
                  <p class="text-gray-600">{{ currentLesson?.description }}</p>
                </div>
                <div class="text-right">
                  <p class="text-sm text-gray-500">{{ currentLesson?.views }}</p>
                  <p class="text-sm text-gray-500">{{ currentLesson?.channel }}</p>
                </div>
              </div>
              <div class="flex items-center justify-between">
                <button
                  @click="handlePrevious"
                  :disabled="!previousLesson"
                  class="px-4 py-2 bg-gray-200 text-gray-700 rounded-button text-sm font-medium hover:bg-gray-300 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  <i class="ri-arrow-left-line mr-1"></i>
                  Previous
                </button>
                <button
                  @click="toggleLessonComplete"
                  :disabled="!canCompleteLesson && !isCompleted"
                  class="px-6 py-2.5 rounded-button font-medium transition-colors"
                  :class="[
                    isCompleted ? 'bg-green-500 text-white hover:bg-green-600' :
                    canCompleteLesson ? 'bg-primary text-white hover:bg-indigo-600' :
                    'bg-gray-300 text-gray-500 cursor-not-allowed'
                  ]"
                  :title="!canCompleteLesson && !isCompleted ? completionBlockedMessage : ''"
                >
                  <i :class="isCompleted ? 'ri-check-circle-line' : 'ri-play-circle-line'" class="mr-1"></i>
                  {{ isCompleted ? 'Completed' : 'Mark Complete' }}
                </button>
                <button
                  @click="handleNext"
                  :disabled="!nextLesson"
                  class="px-4 py-2 bg-primary text-white rounded-button text-sm font-medium hover:bg-indigo-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  Next
                  <i class="ri-arrow-right-line ml-1"></i>
                </button>
              </div>
              <div v-if="!canCompleteLesson && !isCompleted" class="mt-3 p-3 bg-amber-50 border border-amber-200 rounded-lg flex items-center gap-2">
                <i class="ri-information-line text-amber-500"></i>
                <span class="text-sm text-amber-700">{{ completionBlockedMessage }}</span>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-lg shadow-sm p-6">
            <h3 class="text-xl font-semibold mb-4 text-gray-900">Learning Objective</h3>
            <div v-if="currentObjective" class="flex items-start gap-3">
              <i
                class="mt-1 transition-colors duration-200"
                :class="currentObjective.checked ? 'ri-checkbox-circle-fill text-primary' : 'ri-checkbox-blank-circle-line text-gray-300'"
              ></i>
              <div>
                <h4 class="font-medium text-gray-800">{{ currentObjective.title }}</h4>
                <p class="text-sm text-gray-500">{{ currentObjective.description }}</p>
              </div>
            </div>
          </div>
        </div>

        <div class="xl:col-span-1">
          <div class="bg-white rounded-lg shadow-sm p-6 mb-6">
            <h3 class="text-xl font-semibold mb-4 text-gray-900">Lesson Notes</h3>
            <div class="mb-4">
              <textarea
                v-model="newNoteText"
                class="w-full h-32 p-3 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent resize-none"
                placeholder="Take notes while watching..."
              ></textarea>
            </div>
            <div class="flex justify-end mb-4">
              <button
                @click="handleSaveNote"
                :disabled="!newNoteText.trim()"
                class="px-4 py-2 bg-primary text-white rounded-button text-sm font-medium hover:bg-indigo-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
              >
                Save Note
              </button>
            </div>
            <div class="border-t pt-4 space-y-3 max-h-96 overflow-y-auto" v-if="userNotes.length">
              <div v-for="note in userNotes" :key="note.id" class="bg-gray-50 p-3 rounded-lg">
                <div class="flex justify-between items-start gap-4">
                  <p class="text-sm text-gray-700 flex-1">{{ note.content }}</p>
                  <button
                    @click="handleDeleteNote(note.id)"
                    class="text-gray-400 hover:text-red-500 transition-colors"
                  >
                    <i class="ri-delete-bin-line"></i>
                  </button>
                </div>
                <p v-if="note.createdAt" class="text-xs text-gray-400 mt-2">
                  {{ formatDate(note.createdAt) }}
                </p>
              </div>
            </div>
            <div v-else class="text-center text-gray-500 text-sm py-8">
              <i class="ri-file-text-line text-2xl mb-2"></i>
              <p>No notes yet. Start taking notes!</p>
            </div>
          </div>

          <div class="bg-white rounded-lg shadow-sm p-6">
            <h3 class="text-xl font-semibold mb-4 text-gray-900">Course Progress</h3>
            <div class="text-center mb-4">
              <div class="relative w-20 h-20 mx-auto mb-3">
                <svg class="w-20 h-20 transform -rotate-90" viewBox="0 0 100 100">
                  <circle
                    cx="50"
                    cy="50"
                    r="35"
                    stroke="#e5e7eb"
                    stroke-width="8"
                    fill="none"
                  />
                  <circle
                    cx="50"
                    cy="50"
                    r="35"
                    stroke="#6366f1"
                    stroke-width="8"
                    fill="none"
                    :stroke-dasharray="`${circumference} ${circumference}`"
                    :stroke-dashoffset="progressOffset"
                    class="transition-all duration-500 ease-in-out"
                  />
                </svg>
                <div class="absolute inset-0 flex items-center justify-center">
                  <span class="text-sm font-bold text-gray-800">{{ overallProgress }}%</span>
                </div>
              </div>
              <p class="text-sm text-gray-500">Overall Progress</p>
            </div>
            <div class="grid grid-cols-3 gap-2 text-center">
              <div>
                <p class="text-lg font-bold text-green-500">{{ completedLessons }}</p>
                <p class="text-xs text-gray-500">Done</p>
              </div>
              <div>
                <p class="text-lg font-bold text-amber-500">{{ inProgressLessons }}</p>
                <p class="text-xs text-gray-500">Active</p>
              </div>
              <div>
                <p class="text-lg font-bold text-gray-400">{{ remainingLessons }}</p>
                <p class="text-xs text-gray-500">Left</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useCourseStore } from '@/stores/course'
import { useRouter, useRoute } from 'vue-router'

const courseStore = useCourseStore()
const router = useRouter()
const route = useRoute()

const newNoteText = ref('')

const courseType = computed(() => route.params.courseType)
const lessonId = computed(() => parseInt(route.params.lessonId))

onMounted(() => {
  courseStore.initializeUserData(courseType.value)
  if (currentLesson.value && currentLesson.value.status === 'unlocked') {
    courseStore.updateLessonProgress(courseType.value, lessonId.value, 0, 'in-progress')
  }
})

const currentLesson = computed(() => {
  const lessons = courseStore.lessons(courseType.value)
  return lessons.find(l => l.id === lessonId.value)
})

const currentObjective = computed(() => {
  const objectives = courseStore.learningObjectives(courseType.value)
  return objectives.find(obj => obj.lessonId === lessonId.value)
})

const userNotes = computed(() => courseStore.lessonNotes(courseType.value, lessonId.value))
const overallProgress = computed(() => courseStore.overallProgress(courseType.value))
const completedLessons = computed(() => courseStore.completedLessons(courseType.value))
const inProgressLessons = computed(() => courseStore.inProgressLessons(courseType.value))
const remainingLessons = computed(() => courseStore.remainingLessons(courseType.value))

const isCompleted = computed(() => currentLesson.value?.status === 'completed')

const lessons = computed(() => courseStore.lessons(courseType.value))
const currentIndex = computed(() => lessons.value.findIndex(l => l.id === lessonId.value))

const previousLesson = computed(() => {
  const prevIndex = currentIndex.value - 1
  return prevIndex >= 0 ? lessons.value[prevIndex] : null
})

const nextLesson = computed(() => {
  const nextIndex = currentIndex.value + 1
  return nextIndex < lessons.value.length ? lessons.value[nextIndex] : null
})

const canCompleteLesson = computed(() => {
  if (currentIndex.value === 0) return true

  const prevIndex = currentIndex.value - 1
  const previousLesson = lessons.value[prevIndex]
  return previousLesson?.status === 'completed'
})

const completionBlockedMessage = computed(() => {
  if (canCompleteLesson.value) return ''
  return 'Complete the previous lesson first'
})

const circumference = computed(() => 2 * Math.PI * 35)
const progressOffset = computed(() => {
  const progress = overallProgress.value
  return circumference.value * (1 - progress / 100)
})

const getEmbedUrl = (url) => {
  if (!url) return ''
  const videoId = url.match(/(?:youtu\.be\/|youtube\.com\/watch\?v=)([^&\n?#]+)/)
  return videoId ? `https://www.youtube.com/embed/${videoId[1]}` : url
}

const handleVideoLoad = () => {
  console.log('Video loaded')
}

const toggleLessonComplete = () => {
  if (isCompleted.value) {
    courseStore.updateLessonProgress(courseType.value, lessonId.value, 0, 'in-progress')
  } else if (canCompleteLesson.value) {
    courseStore.updateLessonProgress(courseType.value, lessonId.value, 100, 'completed')
  }
}

const handleSaveNote = () => {
  if (newNoteText.value.trim()) {
    courseStore.addLessonNote(courseType.value, lessonId.value, newNoteText.value)
    newNoteText.value = ''
  }
}

const handleDeleteNote = (noteId) => {
  courseStore.deleteLessonNote(courseType.value, lessonId.value, noteId)
}

const handlePrevious = () => {
  if (previousLesson.value) {
    router.push(`/lesson/${courseType.value}/${previousLesson.value.id}`)
  }
}

const handleNext = () => {
  if (nextLesson.value) {
    router.push(`/lesson/${courseType.value}/${nextLesson.value.id}`)
  }
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric'
  })
}

watch(() => route.params.lessonId, () => {
  newNoteText.value = ''
  if (currentLesson.value && currentLesson.value.status === 'unlocked') {
    courseStore.updateLessonProgress(courseType.value, lessonId.value, 0, 'in-progress')
  }
})
</script>

<style scoped>
.rounded-button {
  border-radius: 8px;
}

.bg-primary {
  background-color: #6366f1;
}

.text-primary {
  color: #6366f1;
}

circle {
  transition: stroke-dashoffset 0.5s ease-in-out;
}

iframe {
  border: none;
}
</style>
