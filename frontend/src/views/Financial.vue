<template>
  <div class="min-h-screen flex flex-col font-poppins bg-gray-50">
    <header class="bg-white shadow-sm">
      <div class="flex justify-between items-center px-6 py-4 max-w-7xl mx-auto">
        <div class="flex items-center gap-3">
          <router-link
            to="/dashboard/student"
            class="w-10 h-10 rounded-full bg-gray-100 flex items-center justify-center"
          >
            <i class="ri-arrow-left-s-line text-gray-700"></i>
          </router-link>
          <div>
            <h1 class="text-lg font-semibold text-gray-800">{{ courseConfig.title }}</h1>
            <div class="flex items-center">
              <div class="w-full max-w-[120px] h-2 bg-gray-200 rounded-full overflow-hidden mr-2">
                <div
                  class="h-full bg-primary rounded-full transition-all duration-300"
                  :style="{ width: `${overallProgress}%` }"
                ></div>
              </div>
              <span class="text-xs text-gray-500">{{ overallProgress }}% Complete</span>
            </div>
          </div>
        </div>
      </div>
    </header>

    <main class="flex-1 px-6 py-6 max-w-7xl mx-auto w-full">
      <div class="bg-white rounded-lg shadow-sm p-6 mb-6">
        <div class="flex flex-col sm:flex-row items-start gap-6">
          <div :class="[courseConfig.iconBg, 'w-16 h-16 rounded-xl flex items-center justify-center shrink-0']">
            <i :class="[courseConfig.icon, courseConfig.iconColor, 'text-3xl']"></i>
          </div>
          <div class="flex-1">
            <h2 class="text-2xl font-bold mb-2 text-gray-900">{{ courseConfig.title }}</h2>
            <p class="text-gray-600 mb-4">{{ courseConfig.description }}</p>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 mb-4">
              <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-full bg-blue-100 flex items-center justify-center">
                  <i class="ri-time-line text-blue-500"></i>
                </div>
                <div>
                  <p class="text-sm text-gray-500">Total Time</p>
                  <p class="font-medium text-gray-800">{{ totalDuration }} hours</p>
                </div>
              </div>
              <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-full bg-purple-100 flex items-center justify-center">
                  <i class="ri-book-open-line text-purple-500"></i>
                </div>
                <div>
                  <p class="text-sm text-gray-500">Lessons</p>
                  <p class="font-medium text-gray-800">{{ lessons.length }} Lessons</p>
                </div>
              </div>
              <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-full bg-amber-100 flex items-center justify-center">
                  <i class="ri-trophy-line text-amber-500"></i>
                </div>
                <div>
                  <p class="text-sm text-gray-500">Certificate</p>
                  <p class="font-medium text-gray-800">Included</p>
                </div>
              </div>
            </div>
            <div class="flex gap-4">
              <router-link
                :to="`/lesson/${courseType}/${nextLesson ? nextLesson.id : lessons[0]?.id}`"
                class="px-6 py-2.5 bg-primary text-white rounded-button font-medium hover:bg-indigo-600 transition-colors flex items-center gap-2 whitespace-nowrap no-underline"
              >
                <i class="ri-play-circle-line"></i>
                {{ nextLesson ? 'Continue Learning' : 'Start Course' }}
              </router-link>
            </div>
          </div>
          <div class="flex flex-col items-center shrink-0 mx-auto sm:mx-0">
            <div class="relative w-24 h-24">
              <svg class="w-24 h-24 transform -rotate-90" viewBox="0 0 100 100">
                <circle
                  cx="50"
                  cy="50"
                  r="40"
                  stroke="#e5e7eb"
                  stroke-width="8"
                  fill="none"
                />
                <circle
                  cx="50"
                  cy="50"
                  r="40"
                  stroke="#6366f1"
                  stroke-width="8"
                  fill="none"
                  :stroke-dasharray="`${circumference} ${circumference}`"
                  :stroke-dashoffset="progressOffset"
                  class="transition-all duration-500 ease-in-out"
                />
              </svg>
              <div class="absolute inset-0 flex items-center justify-center">
                <span class="text-lg font-bold text-gray-800">{{ overallProgress }}%</span>
              </div>
            </div>
            <p class="text-sm text-gray-500 mt-2">Completed</p>
          </div>
        </div>
      </div>

      <div class="bg-white rounded-lg shadow-sm p-6 mb-6">
        <div
          class="flex justify-between items-center mb-4 cursor-pointer"
          @click="courseStore.toggleObjectives(courseType)"
        >
          <h3 class="text-xl font-semibold text-gray-900">Learning Objectives</h3>
          <button class="text-primary text-sm font-medium flex items-center gap-1">
            <span>{{ objectivesCollapsed ? 'Expand' : 'Collapse' }}</span>
            <i :class="objectivesCollapsed ? 'ri-arrow-down-s-line' : 'ri-arrow-up-s-line'"></i>
          </button>
        </div>
        <div v-if="!objectivesCollapsed" class="grid md:grid-cols-2 gap-4">
          <div
            v-for="(objective, index) in learningObjectives"
            :key="index"
            class="flex items-start gap-3"
          >
            <i
              class="mt-1 transition-colors duration-200"
              :class="objective.checked ? 'ri-checkbox-circle-fill text-primary' : 'ri-checkbox-blank-circle-line text-gray-300'"
            ></i>
            <div>
              <h4 class="font-medium text-gray-800">{{ objective.title }}</h4>
              <p class="text-sm text-gray-500">{{ objective.description }}</p>
            </div>
          </div>
        </div>
      </div>

      <div class="bg-white rounded-lg shadow-sm p-6 mb-6">
        <div class="flex justify-between items-center mb-6">
          <h3 class="text-xl font-semibold text-gray-900">Course Content</h3>
          <div class="flex items-center gap-4">
            <div class="flex items-center gap-2">
              <div class="w-3 h-3 rounded-full bg-green-500"></div>
              <span class="text-sm text-gray-500">Completed</span>
            </div>
            <div class="flex items-center gap-2">
              <div class="w-3 h-3 rounded-full bg-amber-500"></div>
              <span class="text-sm text-gray-500">In Progress</span>
            </div>
            <div class="flex items-center gap-2">
              <div class="w-3 h-3 rounded-full bg-gray-300"></div>
              <span class="text-sm text-gray-500">Not Started</span>
            </div>
          </div>
        </div>
        <div class="space-y-4">
          <div
            v-for="lesson in lessons"
            :key="lesson.id"
            class="lesson-card p-5 rounded-lg transition-all duration-200"
            :class="{
              'border-2 border-primary shadow-sm bg-white': lesson.status === 'in-progress',
              'border border-gray-100 bg-gray-50': lesson.status === 'completed',
              'border border-gray-100 bg-white': lesson.status === 'locked',
            }"
          >
            <div class="flex items-center justify-between">
              <div class="flex items-center flex-1 min-w-0">
                <div
                  class="w-10 h-10 rounded-full flex items-center justify-center mr-4 shrink-0 transition-colors duration-200"
                  :class="{
                    'bg-green-500': lesson.status === 'completed',
                    'bg-amber-500': lesson.status === 'in-progress',
                    'bg-gray-300': lesson.status === 'locked',
                  }"
                >
                  <i
                    class="text-white"
                    :class="{
                      'ri-check-line': lesson.status === 'completed',
                      'ri-play-line': lesson.status === 'in-progress',
                      'ri-lock-line': lesson.status === 'locked',
                    }"
                  ></i>
                </div>
                <div class="flex-1 min-w-0">
                  <div class="flex justify-between items-center">
                    <h4 class="font-medium text-gray-800 truncate">{{ lesson.title }}</h4>
                    <span class="text-sm text-gray-500 ml-2 shrink-0">{{ lesson.duration }} min</span>
                  </div>
                  <p class="text-sm text-gray-500 mt-1">{{ lesson.description }}</p>
                  <div class="flex items-center mt-3">
                    <div class="w-full h-1.5 bg-gray-200 rounded-full overflow-hidden mr-2">
                      <div
                        class="h-full rounded-full transition-all duration-300"
                        :class="{
                          'bg-green-500': lesson.status === 'completed',
                          'bg-amber-500': lesson.status === 'in-progress',
                          'bg-gray-300': lesson.status === 'locked',
                        }"
                        :style="{ width: lesson.progress + '%' }"
                      ></div>
                    </div>
                    <span class="text-xs text-gray-500">{{ lesson.progress }}%</span>
                  </div>
                </div>
              </div>
              <div class="flex items-center gap-2 ml-4 shrink-0">
                <button
                  v-if="lesson.status === 'completed'"
                  @click="downloadLessonSummary(lesson)"
                  :disabled="isDownloadingLesson === lesson.id"
                  class="px-3 py-1.5 bg-gray-100 text-gray-600 rounded-button text-sm font-medium hover:bg-gray-200 transition-colors whitespace-nowrap disabled:opacity-50"
                >
                  <i v-if="isDownloadingLesson === lesson.id" class="ri-loader-4-line animate-spin"></i>
                  <i v-else class="ri-download-line"></i>
                </button>

                <router-link
                  v-if="lesson.status !== 'locked'"
                  :to="`/lesson/${courseType}/${lesson.id}`"
                  class="px-4 py-1.5 rounded-button text-sm font-medium whitespace-nowrap transition-colors no-underline"
                  :class="{
                    'bg-primary text-white hover:bg-indigo-600': lesson.status === 'in-progress' || lesson.status === 'unlocked',
                    'bg-gray-200 text-gray-700 hover:bg-gray-300': lesson.status === 'completed',
                  }"
                >
                  {{ lesson.status === 'completed' ? 'Review' : 'Continue' }}
                </router-link>
                <span
                  v-else
                  class="px-4 py-1.5 rounded-button text-sm font-medium whitespace-nowrap transition-colors bg-gray-200 text-gray-500 cursor-not-allowed"
                >
                  Locked
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
        <div class="bg-white rounded-lg shadow-sm p-6">
          <h3 class="text-xl font-semibold mb-4 text-gray-900">My Notes</h3>
          <div class="mb-4">
            <textarea
              v-model="newNoteText"
              class="w-full h-32 p-3 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent resize-none"
              placeholder="Add your notes here..."
            ></textarea>
          </div>
          <div class="flex justify-end">
            <button
              @click="handleSaveNote"
              :disabled="!newNoteText.trim()"
              class="px-4 py-2 bg-primary text-white rounded-button text-sm font-medium hover:bg-indigo-600 transition-colors whitespace-nowrap disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Save Note
            </button>
          </div>
          <div class="mt-4 border-t pt-4 space-y-3" v-if="userNotes.length">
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
        </div>

        <div class="bg-white rounded-lg shadow-sm p-6">
          <h3 class="text-xl font-semibold mb-4 text-gray-900">Your Progress</h3>
          <div class="flex justify-center mb-6">
            <div class="text-center">
              <div class="relative w-32 h-32 mb-4">
                <svg class="w-32 h-32 transform -rotate-90" viewBox="0 0 100 100">
                  <circle
                    cx="50"
                    cy="50"
                    r="35"
                    stroke="#e5e7eb"
                    stroke-width="6"
                    fill="none"
                  />
                  <circle
                    cx="50"
                    cy="50"
                    r="35"
                    stroke="#6366f1"
                    stroke-width="6"
                    fill="none"
                    :stroke-dasharray="`${circumferenceSmall} ${circumferenceSmall}`"
                    :stroke-dashoffset="progressOffsetSmall"
                    class="transition-all duration-500 ease-in-out"
                  />
                </svg>
                <div class="absolute inset-0 flex flex-col items-center justify-center">
                  <span class="text-2xl font-bold text-gray-800">
                    {{ completedLessons }}/{{ lessons.length }}
                  </span>
                  <span class="text-xs text-gray-500">Lessons</span>
                </div>
              </div>
              <div class="grid grid-cols-3 gap-4">
                <div class="text-center">
                  <p class="text-lg font-bold text-green-500">{{ completedLessons }}</p>
                  <p class="text-xs text-gray-500">Completed</p>
                </div>
                <div class="text-center">
                  <p class="text-lg font-bold text-amber-500">{{ inProgressLessons }}</p>
                  <p class="text-xs text-gray-500">In Progress</p>
                </div>
                <div class="text-center">
                  <p class="text-lg font-bold text-gray-400">{{ remainingLessons }}</p>
                  <p class="text-xs text-gray-500">Remaining</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="bg-white rounded-lg shadow-sm p-6 mb-6">
        <h3 class="text-xl font-semibold mb-4 text-gray-900">Achievements</h3>
        <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
          <div
            v-for="ach in achievements"
            :key="ach.name"
            class="flex flex-col items-center p-4 rounded-lg transition-all duration-200"
            :class="ach.unlocked ? 'bg-amber-50 border border-amber-200' : 'bg-gray-50 border border-gray-200'"
            :title="ach.name"
          >
            <div
              class="w-12 h-12 rounded-full flex items-center justify-center mb-2 transition-colors duration-200"
              :class="ach.unlocked ? 'bg-amber-100' : 'bg-gray-100'"
            >
              <i
                class="text-xl transition-colors duration-200"
                :class="[ach.icon, ach.unlocked ? 'text-amber-500' : 'text-gray-400']"
              ></i>
            </div>
            <p class="text-xs text-center font-medium" :class="ach.unlocked ? 'text-amber-700' : 'text-gray-500'">
              {{ ach.name }}
            </p>
          </div>
        </div>
      </div>

      <div class="bg-primary bg-opacity-5 rounded-lg p-6 flex flex-col md:flex-row items-center justify-between">
        <div>
          <h3 class="text-xl font-semibold mb-2 text-primary">
            Ready to continue your learning journey?
          </h3>
          <p class="text-gray-600 mb-4 md:mb-0">
            {{ nextLesson ? `Pick up where you left off in ${nextLesson.title}` : 'Start your first lesson!' }}
          </p>
        </div>
        <div class="flex gap-4">
          <router-link to="/dashboard/student">
            <button
              class="px-5 py-2.5 bg-white border border-gray-200 text-gray-700 rounded-button font-medium hover:bg-gray-50 transition-colors whitespace-nowrap"
            >
              Back to Dashboard
            </button>
          </router-link>
          <router-link
            v-if="nextLesson"
            :to="`/lesson/${courseType}/${nextLesson.id}`"
            class="px-5 py-2.5 bg-primary text-white rounded-button font-medium hover:bg-indigo-600 transition-colors flex items-center gap-2 whitespace-nowrap no-underline"
          >
            <i class="ri-play-circle-line"></i>
            Continue Learning
          </router-link>
          <router-link
            v-else
            :to="`/lesson/${courseType}/${lessons[0]?.id}`"
            class="px-5 py-2.5 bg-primary text-white rounded-button font-medium hover:bg-indigo-600 transition-colors flex items-center gap-2 whitespace-nowrap no-underline"
          >
            <i class="ri-play-circle-line"></i>
            Start Course
          </router-link>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useCourseStore } from '@/stores/course'
import { useUserStore } from '@/stores/userStore'
import { useRouter, useRoute } from 'vue-router'
import axios from 'axios'

const courseStore = useCourseStore()
const userStore = useUserStore()
const router = useRouter()
const route = useRoute()

const newNoteText = ref('')
const isDownloadingLesson = ref(null)

const courseType = computed(() => route.params.courseType || 'financial')

onMounted(() => {
  courseStore.initializeUserData(courseType.value)
})

const courseConfig = computed(() => courseStore.getCourseConfig(courseType.value) || {})
const nextLesson = computed(() => courseStore.getNextLesson(courseType.value))
const learningObjectives = computed(() => courseStore.learningObjectives(courseType.value))
const lessons = computed(() => courseStore.lessons(courseType.value))
const userNotes = computed(() => courseStore.userNotes(courseType.value))
const achievements = computed(() => courseStore.achievements(courseType.value))
const overallProgress = computed(() => courseStore.overallProgress(courseType.value))
const completedLessons = computed(() => courseStore.completedLessons(courseType.value))
const inProgressLessons = computed(() => courseStore.inProgressLessons(courseType.value))
const remainingLessons = computed(() => courseStore.remainingLessons(courseType.value))

const objectivesCollapsed = computed(() => {
  const userData = courseStore.getCurrentCourseData(courseType.value)
  return userData?.objectivesCollapsed ?? false
})

const totalDuration = computed(() => {
  const total = lessons.value.reduce((sum, lesson) => sum + lesson.duration, 0)
  return Math.round(total / 60 * 10) / 10
})

const circumference = computed(() => 2 * Math.PI * 40)
const progressOffset = computed(() => {
  const progress = overallProgress.value
  return circumference.value * (1 - progress / 100)
})

const circumferenceSmall = computed(() => 2 * Math.PI * 35)
const progressOffsetSmall = computed(() => {
  const progress = overallProgress.value
  return circumferenceSmall.value * (1 - progress / 100)
})

const handleSaveNote = () => {
  if (newNoteText.value.trim()) {
    courseStore.addNote(courseType.value, newNoteText.value)
    newNoteText.value = ''
  }
}

const handleDeleteNote = (noteId) => {
  courseStore.deleteNote(courseType.value, noteId)
}

const downloadLessonSummary = async (lesson) => {
  isDownloadingLesson.value = lesson.id

  try {
    const response = await axios.post('/api/genai/lesson/summary', {
      lesson_link: lesson.videoUrl
    })

    if (response.data.summary) {
      const blob = new Blob([response.data.summary], { type: 'text/plain' })
      const url = window.URL.createObjectURL(blob)
      const link = document.createElement('a')
      link.href = url
      link.download = `${lesson.title.replace(/[^a-zA-Z0-9]/g, '_')}_summary.txt`
      document.body.appendChild(link)
      link.click()
      document.body.removeChild(link)
      window.URL.revokeObjectURL(url)
    }
  } catch (error) {
    console.error('Error downloading summary:', error)
    alert('Failed to download summary. Please try again.')
  } finally {
    isDownloadingLesson.value = null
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
</script>

<style scoped>
.lesson-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
}

.rounded-button {
  border-radius: 8px;
}

.bg-primary {
  background-color: #6366f1;
}

.text-primary {
  color: #6366f1;
}

.border-primary {
  border-color: #6366f1;
}

circle {
  transition: stroke-dashoffset 0.5s ease-in-out;
}

.no-underline {
  text-decoration: none;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.animate-spin {
  animation: spin 1s linear infinite;
}
</style>
