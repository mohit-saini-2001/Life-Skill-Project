<template>
  <div class="min-h-screen flex flex-col">
    <ProfileHeader
      :name="user.name"
      :role="user.role"
      :details="user.details"
      :profile-picture="user.profilePicture"
      @logout="logout"
    />
    <main class="flex-1 px-6 py-6">
      <div class="mb-6">
        <h2 class="text-2xl font-bold">Today's Tasks</h2>
        <p class="text-gray-500">{{ formattedDate }}</p>
      </div>

      <div class="bg-white rounded-lg shadow-sm p-5 mb-6">
        <div class="flex justify-between items-center mb-3">
          <h3 class="font-semibold">Daily Progress</h3>
          <span class="text-sm text-gray-500">{{ completedTasksCount }}/{{ todaysTasks.length }} tasks completed</span>
        </div>
        <div class="w-full h-3 bg-gray-100 rounded-full overflow-hidden">
          <div class="h-full bg-primary rounded-full transition-all duration-500" :style="{ width: progressPercentage + '%' }"></div>
        </div>
        <div class="flex justify-between mt-5">
          <div class="text-center">
            <div class="text-2xl font-bold text-primary">{{ completedTasksCount }}</div>
            <div class="text-xs text-gray-500">Completed</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-amber-500">{{ remainingTasksCount }}</div>
            <div class="text-xs text-gray-500">Remaining</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-blue-500">{{ inProgressTasksCount }}</div>
            <div class="text-xs text-gray-500">In Progress</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-indigo-500">{{ todaysTasks.length }}</div>
            <div class="text-xs text-gray-500">Total</div>
          </div>
        </div>
      </div>

      <div v-if="isLoading" class="bg-white rounded-lg shadow-sm p-5 mb-6 text-center">
        <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary mx-auto"></div>
        <p class="mt-2 text-gray-500">Loading tasks...</p>
      </div>

      <div v-else-if="!isLoading && todaysTasks.length === 0" class="bg-white rounded-lg shadow-sm p-5 mb-6 text-center">
        <i class="ri-task-line text-4xl text-gray-300 mb-2"></i>
        <h3 class="font-semibold text-gray-600 mb-1">No tasks for today</h3>
        <p class="text-sm text-gray-500">Add your first task below to get started!</p>
      </div>

      <div v-else class="bg-white rounded-lg shadow-sm p-5 mb-6">
        <h3 class="font-semibold mb-4">Today's Timeline</h3>
        <div class="relative">
          <div class="absolute left-[15px] top-0 bottom-0 w-[2px] bg-gray-200"></div>
          <div v-for="task in sortedTodaysTasks" :key="task.id" class="mb-6 relative task-item">
            <div class="flex items-start group">
              <div class="w-8 h-8 rounded-full flex items-center justify-center z-10" :class="getTaskTimelineIcon(task).bg">
                <i :class="[getTaskTimelineIcon(task).icon, getTaskTimelineIcon(task).text]"></i>
              </div>
              <div class="ml-4 rounded-lg p-3 flex-1" :class="getTaskCardClass(task)">
                <div class="flex justify-between items-center">
                  <span class="text-sm font-medium" :class="{ 'line-through text-gray-400': task.completed }">{{ task.name }}</span>
                  <div class="flex items-center gap-2">
                    <span class="text-xs" :class="task.completed ? 'text-gray-400' : 'text-gray-500'">{{ formatTaskTime(task.time) }}</span>
                    <div v-if="!task.completed" class="flex gap-1">
                      <button @click="openEditModal(task)" class="w-6 h-6 rounded bg-gray-100 flex items-center justify-center hover:bg-gray-200 transition-colors">
                        <i class="ri-pencil-line text-gray-600 text-sm"></i>
                      </button>
                      <button @click="openDeleteModal(task)" class="w-6 h-6 rounded bg-gray-100 flex items-center justify-center hover:bg-gray-200 transition-colors">
                        <i class="ri-delete-bin-line text-gray-600 text-sm"></i>
                      </button>
                    </div>
                  </div>
                </div>
                <div class="flex items-center mt-1">
                  <span class="text-xs px-2 py-0.5 rounded-full" :class="getCategoryDisplayClass(task.category_name || task.category)">{{ task.category_name || task.category || 'Uncategorized' }}</span>
                  <span v-if="!task.completed" class="text-xs ml-2 font-medium" :class="getPriorityClass(task.priority)">{{ formatPriority(task.priority) }} Priority</span>
                  <span v-else class="text-xs text-gray-400 ml-2">Completed</span>
                </div>
                <div class="flex justify-between items-center mt-3">
                  <div class="flex items-center">
                    <i class="ri-time-line text-gray-400 mr-1"></i>
                    <span class="text-xs text-gray-500">{{ task.duration || 30 }} minutes</span>
                  </div>
                  <label v-if="!task.completed" class="custom-checkbox">
                    <input type="checkbox" class="custom-checkbox-input" :disabled="task.completed" :checked="task.completed" @change="toggleTaskCompletion(task)" />
                    <div class="custom-checkbox-box"><i class="ri-check-line"></i></div>
                    <span class="text-xs ml-2">Mark as done</span>
                  </label>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
        <div class="bg-white rounded-lg shadow-sm p-5">
          <h3 class="font-semibold mb-4">Add New Task</h3>
          <div class="mb-4">
            <label class="block text-sm font-medium text-gray-700 mb-1">Task Name</label>
            <input v-model="newTask.name" type="text" class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent" placeholder="Enter task name" />
          </div>
          <div class="grid grid-cols-2 gap-4 mb-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Start Time</label>
              <input v-model="newTask.time" type="time" class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent" />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Duration (min)</label>
              <input v-model.number="newTask.duration" type="number" class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent" placeholder="30" />
            </div>
          </div>
          <div class="mb-4">
            <label class="block text-sm font-medium text-gray-700 mb-2">Category</label>
            <div class="grid grid-cols-4 gap-3">
              <label v-for="cat in categories" :key="cat.id" class="flex flex-col items-center cursor-pointer group">
                <input type="radio" name="category" :value="cat.id" v-model="newTask.category_id" class="sr-only" />
                <div class="w-12 h-12 rounded-xl flex items-center justify-center mb-1 transition-all duration-300 border-2 shadow-sm hover:shadow-lg group-hover:scale-105"
                     :class="newTask.category_id === cat.id ? 'border-white shadow-lg scale-105 ring-4 ring-blue-500/30' : 'border-gray-100 hover:border-gray-200'"
                     :style="{ backgroundColor: getCategoryColor(cat.color) }">
                  <i class="text-lg text-white" :class="cat.logo || 'ri-folder-line'"></i>
                </div>
                <span class="text-xs font-medium text-gray-700 text-center leading-tight">{{ cat.name }}</span>
              </label>
              <button @click="openAddCategoryModal" class="flex flex-col items-center justify-center cursor-pointer group">
                <div class="w-12 h-12 rounded-xl bg-gradient-to-br from-gray-50 to-gray-100 flex items-center justify-center mb-1 hover:from-gray-100 hover:to-gray-200 transition-all duration-300 border-2 border-dashed border-gray-300 hover:border-gray-400 group-hover:scale-105 shadow-sm hover:shadow-lg">
                  <i class="ri-add-line text-gray-500 text-lg"></i>
                </div>
                <span class="text-xs text-gray-500 font-medium">Add New</span>
              </button>
            </div>
          </div>
          <div class="mb-5">
            <label class="block text-sm font-medium text-gray-700 mb-1">Priority</label>
            <div class="flex space-x-3">
              <label v-for="p in priorities" :key="p" class="custom-radio flex-1">
                <input type="radio" name="priority" :value="p" v-model="newTask.priority" class="custom-radio-input" />
                <div class="custom-radio-button"></div>
                <span class="text-sm">{{ p }}</span>
              </label>
            </div>
          </div>
          <button @click="addTask" :disabled="isAddingTask || !newTask.name.trim()" class="w-full bg-primary text-white py-2 rounded-button font-medium hover:bg-indigo-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed">
            {{ isAddingTask ? 'Adding...' : 'Add Task' }}
          </button>
        </div>

        <div class="bg-white rounded-lg shadow-sm p-5">
          <div class="flex justify-between items-center mb-4">
            <h3 class="font-semibold flex items-center">
              <i class="ri-emotion-line text-lg mr-2 text-blue-500"></i>
              Daily Mood Check-in
            </h3>
            <div class="text-xs text-gray-500">{{ formattedDate.split(',')[0] }}</div>
          </div>

          <div v-if="!currentMood" class="text-center">
            <p class="text-sm text-gray-600 mb-4">How are you feeling today?</p>
            <div class="grid grid-cols-2 gap-3 mb-4">
              <div v-for="mood in moods" :key="mood.value" @click="handleMoodSelection(mood)"
                   class="flex items-center p-3 rounded-xl cursor-pointer transition-all duration-200 hover:shadow-md border-2 border-gray-100 dark:border-gray-100 bg-white dark:from-gray-700 dark:to-gray-800 hover:border-gray-200 dark:hover:border-gray-100 group">
                <div class="w-10 h-10 rounded-full flex items-center justify-center mr-3 transition-transform group-hover:scale-110" :class="mood.bgClass">
                  <i :class="mood.icon" class="text-xl" :style="{ color: mood.color }"></i>
                </div>
                <div class="flex-1 text-left">
                  <span class="text-sm font-medium !text-gray-500 dark:text-white">{{ mood.label }}</span>
                </div>
              </div>
            </div>
            <p class="text-xs text-gray-500">Your mood helps us understand your daily patterns</p>
          </div>

          <div v-else class="text-center">
            <div class="p-4 bg-gradient-to-br from-green-50 to-emerald-50 rounded-xl border border-green-200 mb-4">
              <div class="w-16 h-16 rounded-full mx-auto mb-3 flex items-center justify-center shadow-sm" :class="getMoodById(currentMood).bgClass">
                <i :class="getMoodById(currentMood).icon" class="text-3xl" :style="{ color: getMoodById(currentMood).color }"></i>
              </div>
              <p class="text-sm font-semibold text-gray-800 mb-1">{{ getMoodById(currentMood).label }}</p>
              <p class="text-xs text-green-700 flex items-center justify-center">
                <i class="ri-check-circle-fill text-green-600 mr-1"></i>
                Mood logged for today
              </p>
            </div>
            <p class="text-xs text-gray-500">Thank you for sharing your mood today!</p>
          </div>
        </div>

        <div class="bg-white rounded-lg shadow-sm p-5">
          <h3 class="font-semibold mb-4">Focus Tools</h3>
          <div class="flex flex-col items-center">
            <div class="pomodoro-timer relative mb-4" :style="{ background: pomodoroGradient }">
              <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[90%] h-[90%] bg-white rounded-full flex items-center justify-center shadow-inner">
                <div class="pomodoro-time text-3xl font-bold text-gray-800">{{ pomodoro.displayTime }}</div>
              </div>
            </div>

            <div class="flex gap-2 mb-4">
              <button v-for="preset in pomodoroPresets" :key="preset.name" @click="setPomodoro(preset)"
                      class="px-2 py-1 text-xs bg-gray-100 hover:bg-gray-200 rounded transition-colors"
                      :class="{ 'bg-blue-100 text-blue-600': pomodoro.totalMinutes === preset.minutes }">
                {{ preset.name }}
              </button>
            </div>

            <div class="flex items-center gap-3 mb-4">
              <button @click="adjustTime(-1)" :disabled="pomodoro.isRunning"
                      class="w-8 h-8 rounded-full bg-gray-100 hover:bg-gray-200 flex items-center justify-center disabled:opacity-50">
                <i class="ri-subtract-line text-sm"></i>
              </button>
              <span class="text-sm font-medium w-16 text-center">{{ pomodoro.totalMinutes }}m</span>
              <button @click="adjustTime(1)" :disabled="pomodoro.isRunning"
                      class="w-8 h-8 rounded-full bg-gray-100 hover:bg-gray-200 flex items-center justify-center disabled:opacity-50">
                <i class="ri-add-line text-sm"></i>
              </button>
            </div>

            <div class="flex space-x-3 mb-6">
              <button @click="togglePomodoro" class="px-4 py-2 bg-primary text-white rounded-button font-medium hover:bg-indigo-600 transition-colors whitespace-nowrap">
                {{ pomodoro.isRunning ? 'Pause' : 'Start Focus' }}
              </button>
              <button @click="resetPomodoro" class="px-4 py-2 bg-gray-100 text-gray-700 rounded-button font-medium hover:bg-gray-200 transition-colors whitespace-nowrap">Reset</button>
            </div>
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="bg-white rounded-lg shadow-sm p-5">
          <div class="flex justify-between items-center mb-4">
            <h3 class="font-semibold">Weekly Statistics</h3>
          </div>
          <div class="grid grid-cols-1 gap-4">
            <div ref="taskCompletionChartEl" class="h-64"></div>
            <div ref="categoryDistributionChartEl" class="h-64"></div>
          </div>
        </div>
        <div class="bg-white rounded-lg shadow-sm p-5">
          <div class="flex justify-between items-center mb-4">
            <h3 class="font-semibold">Learning Modules</h3>
            <span class="text-sm text-gray-500">Your Progress</span>
          </div>

          <router-link to="/lesson/financial" class="block border border-gray-200 rounded-lg p-4 hover:shadow-md hover:border-primary/30 transition-all duration-200 group mb-4">
            <div class="flex items-center">
              <div class="w-12 h-12 rounded-lg bg-green-100 flex items-center justify-center mr-4">
                <i class="ri-money-dollar-circle-line text-2xl text-green-600"></i>
              </div>
              <div class="flex-1">
                <h4 class="font-medium group-hover:text-primary transition-colors">Financial Literacy Course</h4>
                <div class="flex items-center mt-1">
                  <div class="w-full h-2 bg-gray-100 rounded-full overflow-hidden mr-2">
                    <div class="h-full bg-green-500 rounded-full transition-all duration-300"
                        :style="{ width: financialProgress + '%' }"></div>
                  </div>
                  <span class="text-xs text-gray-500">{{ financialProgress }}%</span>
                </div>
                <div class="text-xs text-gray-500 mt-1">{{ financialCompletedLessons }}/{{ financialTotalLessons }} lessons completed</div>
              </div>
              <div class="ml-2 w-8 h-8 flex items-center justify-center text-gray-400 group-hover:text-primary transition-colors">
                <i class="ri-arrow-right-s-line"></i>
              </div>
            </div>
          </router-link>

          <router-link to="/lesson/communication" class="block border border-gray-200 rounded-lg p-4 hover:shadow-md hover:border-primary/30 transition-all duration-200 group">
            <div class="flex items-center">
              <div class="w-12 h-12 rounded-lg bg-pink-100 flex items-center justify-center mr-4">
                <i class="ri-heart-3-line text-2xl text-pink-600"></i>
              </div>
              <div class="flex-1">
                <h4 class="font-medium group-hover:text-primary transition-colors">Social Emotional Learning</h4>
                <div class="flex items-center mt-1">
                  <div class="w-full h-2 bg-gray-100 rounded-full overflow-hidden mr-2">
                    <div class="h-full bg-pink-500 rounded-full transition-all duration-300"
                        :style="{ width: communicationProgress + '%' }"></div>
                  </div>
                  <span class="text-xs text-gray-500">{{ communicationProgress }}%</span>
                </div>
                <div class="text-xs text-gray-500 mt-1">{{ communicationCompletedLessons }}/{{ communicationTotalLessons }} lessons completed</div>
              </div>
              <div class="ml-2 w-8 h-8 flex items-center justify-center text-gray-400 group-hover:text-primary transition-colors">
                <i class="ri-arrow-right-s-line"></i>
              </div>
            </div>
          </router-link>
        </div>
      </div>
    </main>

    <div v-if="modals.showEditTask" class="fixed inset-0 bg-gray-900/20 backdrop-blur-sm flex items-center justify-center z-50">
      <div class="bg-white rounded-lg p-6 w-96">
        <h3 class="text-lg font-semibold mb-4">Edit Task</h3>
        <div class="mb-4">
          <label class="block text-sm font-medium text-gray-700 mb-1">Task Name</label>
          <input type="text" v-model="editableTask.name" class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent" />
        </div>
        <div class="flex justify-end gap-2">
          <button @click="closeEditModal" class="px-4 py-2 bg-gray-100 text-gray-700 rounded-button font-medium hover:bg-gray-200 transition-colors">Cancel</button>
          <button @click="saveTaskChanges" :disabled="isUpdatingTask" class="px-4 py-2 bg-primary text-white rounded-button font-medium hover:bg-indigo-600 transition-colors disabled:opacity-50">
            {{ isUpdatingTask ? 'Saving...' : 'Save Changes' }}
          </button>
        </div>
      </div>
    </div>

    <div v-if="modals.showDeleteConfirm" class="fixed inset-0 bg-gray-900/20 backdrop-blur-sm flex items-center justify-center z-50">
      <div class="bg-white rounded-lg p-6 w-96">
        <h3 class="text-lg font-semibold mb-4">Delete Task</h3>
        <p class="text-gray-600 mb-6">Are you sure you want to delete this task? This action cannot be undone.</p>
        <div class="flex justify-end gap-2">
          <button @click="closeDeleteModal" class="px-4 py-2 bg-gray-100 text-gray-700 rounded-button font-medium hover:bg-gray-200 transition-colors">Cancel</button>
          <button @click="confirmDeleteTask" :disabled="isDeletingTask" class="px-4 py-2 bg-red-500 text-white rounded-button font-medium hover:bg-red-600 transition-colors disabled:opacity-50">
            {{ isDeletingTask ? 'Deleting...' : 'Delete' }}
          </button>
        </div>
      </div>
    </div>

    <div v-if="modals.showAddCategory" class="fixed inset-0 bg-gray-900/20 backdrop-blur-sm flex items-center justify-center z-50">
      <div class="bg-white rounded-lg p-6 w-96">
        <h3 class="text-lg font-semibold mb-4">Add New Category</h3>
        <div class="mb-4">
          <label class="block text-sm font-medium text-gray-700 mb-1">Category Name</label>
          <input type="text" v-model="newCategory.name" class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent" placeholder="Enter category name" />
        </div>
        <div class="mb-4">
          <label class="block text-sm font-medium text-gray-700 mb-1">Icon</label>
          <div class="grid grid-cols-5 gap-2">
            <button v-for="(icon, index) in availableIcons" :key="index" @click="newCategory.logo = icon" class="w-10 h-10 rounded-lg bg-gray-100 flex items-center justify-center hover:bg-gray-200 transition-colors" :class="{ 'bg-blue-500 text-white ring-2 ring-blue-300': newCategory.logo === icon }">
              <i :class="icon" class="text-lg"></i>
            </button>
          </div>
        </div>
        <div class="mb-4">
          <label class="block text-sm font-medium text-gray-700 mb-1">Color</label>
          <div class="grid grid-cols-5 gap-3">
            <button v-for="color in availableColors" :key="color" @click="newCategory.color = color" class="w-12 h-12 rounded-xl border-2 transition-all duration-300 hover:scale-110 hover:shadow-lg flex items-center justify-center"
                    :class="newCategory.color === color ? 'border-white ring-4 ring-blue-500/50 scale-110 shadow-lg' : 'border-gray-200'"
                    :style="`background-color: ${color}`">
              <i v-if="newCategory.color === color" class="ri-check-line text-white text-xl font-bold"></i>
            </button>
          </div>
        </div>
        <div class="flex justify-end gap-2">
          <button @click="closeAddCategoryModal" class="px-4 py-2 bg-gray-100 text-gray-700 rounded-button font-medium hover:bg-gray-200 transition-colors">Cancel</button>
          <button @click="saveNewCategory" :disabled="isAddingCategory || !newCategory.name.trim() || !newCategory.logo || !newCategory.color" class="px-4 py-2 bg-primary text-white rounded-button font-medium hover:bg-indigo-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed">
            {{ isAddingCategory ? 'Adding...' : 'Add Category' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, onUnmounted, computed, watch } from 'vue'
import { useRouter } from 'vue-router'
import * as echarts from 'echarts'
import ProfileHeader from '../components/ProfileHeader.vue'
import { useUserStore } from '@/stores/userStore'
import { useCourseStore } from '@/stores/course'
import axios from 'axios'
import CryptoJS from 'crypto-js'

const API_BASE_URL = '/api/student'
const userStore = useUserStore()
const router = useRouter()
const STUDENT_ID = computed(() => userStore.userId)
const courseStore = useCourseStore()

const priorities = ['High', 'Medium', 'Low']
const isLoading = ref(false)
const isAddingTask = ref(false)
const isUpdatingTask = ref(false)
const isDeletingTask = ref(false)
const isAddingCategory = ref(false)

const user = reactive({ name: '', role: '', details: '', profilePicture: '' })
const modals = reactive({ showEditTask: false, showDeleteConfirm: false, showAddCategory: false })
const tasks = ref([])
const categories = ref([])
const currentMood = ref(null)
const weeklyStats = ref({})

const moods = [
  { label: 'Happy', icon: 'ri-emotion-happy-line', bgClass: 'bg-green-100', color: '#22c55e', value: 'Happy' },
  { label: 'Neutral', icon: 'ri-emotion-normal-line', bgClass: 'bg-blue-100', color: '#3b82f6', value: 'Neutral' },
  { label: 'Sad', icon: 'ri-emotion-sad-line', bgClass: 'bg-yellow-100', color: '#f59e0b', value: 'Sad' },
  { label: 'Stressed', icon: 'ri-emotion-unhappy-line', bgClass: 'bg-orange-100', color: '#f97316', value: 'Stressed' },
  { label: 'Tired', icon: 'ri-emotion-sad-line', bgClass: 'bg-red-100', color: '#ef4444', value: 'Tired' },
  { label: 'Excited', icon: 'ri-emotion-happy-line', bgClass: 'bg-purple-100', color: '#8b5cf6', value: 'Excited' }
]

const newTask = reactive({ name: '', time: '12:00', duration: 30, category_id: null, priority: 'Medium', snooze: 'NO_SNOOZE', notes: '', days_of_week: '1111100' })
const newCategory = reactive({ name: '', logo: '', color: '' })

const availableIcons = ['ri-book-line', 'ri-briefcase-line', 'ri-palette-line', 'ri-music-line', 'ri-basketball-line', 'ri-heart-line', 'ri-home-line', 'ri-gamepad-line', 'ri-camera-line', 'ri-car-line', 'ri-money-dollar-circle-line', 'ri-chat-smile-3-line', 'ri-time-line', 'ri-star-line', 'ri-lightbulb-line']

const availableColors = ['#1E40AF', '#059669', '#D97706', '#7C3AED', '#DC2626', '#0891B2', '#EA580C', '#65A30D', '#DB2777', '#4F46E5']

let taskToEdit = ref(null)
let editableTask = reactive({ name: '' })
let taskToDelete = ref(null)

const pomodoro = reactive({
  minutes: 25,
  seconds: 0,
  totalMinutes: 25,
  isRunning: false,
  timerId: null,
  displayTime: '25:00'
})

const pomodoroPresets = [
  { name: '25m', minutes: 25 },
  { name: '30m', minutes: 30 },
  { name: '45m', minutes: 45 },
  { name: '55m', minutes: 55 },
  { name: '90m', minutes: 90 }
]

const formattedDate = computed(() => new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' }))

const todaysTasks = computed(() => {
  const today = new Date()
  const todayStr = today.toISOString().split('T')[0]
  return tasks.value.filter(task => {
    if (task.start_date) {
      const taskDate = new Date(task.start_date)
      return taskDate.toISOString().split('T')[0] === todayStr
    }
    return true
  })
})

const completedTasksCount = computed(() => todaysTasks.value.filter(t => t.completed).length)
const remainingTasksCount = computed(() => todaysTasks.value.filter(t => !t.completed).length)
const inProgressTasksCount = computed(() => {
  const now = new Date()
  const currentHour = now.getHours()
  const currentMinute = now.getMinutes()

  return todaysTasks.value.filter(t => {
    if (t.completed) return false
    const taskTime = timeToMinutes(t.time)
    const currentTime = currentHour * 60 + currentMinute
    const taskEndTime = taskTime + (t.duration || 30)
    return currentTime >= taskTime && currentTime <= taskEndTime
  }).length
})

const progressPercentage = computed(() => todaysTasks.value.length > 0 ? Math.round((completedTasksCount.value / todaysTasks.value.length) * 100) : 0)

const sortedTodaysTasks = computed(() => [...todaysTasks.value].sort((a, b) => timeToMinutes(a.time) - timeToMinutes(b.time)))

const currentTask = computed(() => {
  const now = new Date()
  return sortedTodaysTasks.value.find(t => !t.completed && timeToDate(t.time) >= now) || sortedTodaysTasks.value.find(t => !t.completed)
})

const pomodoroGradient = computed(() => {
  const totalSeconds = pomodoro.totalMinutes * 60
  const elapsedSeconds = totalSeconds - (pomodoro.minutes * 60 + pomodoro.seconds)
  const progress = (elapsedSeconds / totalSeconds) * 100
  return `conic-gradient(#6366f1 ${progress}%, #e5e7eb 0%)`
})

const financialProgress = computed(() => courseStore.overallProgress('financial'))
const financialCompletedLessons = computed(() => courseStore.completedLessons('financial'))
const financialTotalLessons = computed(() => courseStore.lessons('financial').length)
const communicationProgress = computed(() => courseStore.overallProgress('communication'))
const communicationCompletedLessons = computed(() => courseStore.completedLessons('communication'))
const communicationTotalLessons = computed(() => courseStore.lessons('communication').length)

onMounted(async () => {
  if (!userStore.isAuthenticated) {
    router.push('/')
    return
  }
  courseStore.initializeUserData('financial')
  courseStore.initializeUserData('communication')
  await fetchCategories()
  await fetchDashboardData()
  initCharts()
  window.addEventListener('resize', resizeCharts)
  if (userStore.userEmail) {
    const hash = CryptoJS.SHA256(userStore.userEmail.trim().toLowerCase()).toString(CryptoJS.enc.Hex)
    user.profilePicture = `https://0.gravatar.com/avatar/${hash}`
  }
})

onUnmounted(() => {
  window.removeEventListener('resize', resizeCharts)
  if (pomodoro.timerId) clearInterval(pomodoro.timerId)
})

async function fetchCategories() {
  try {
    const response = await axios.get(`${API_BASE_URL}/categories/${STUDENT_ID.value}`)
    categories.value = response.data
    if (categories.value.length > 0 && !newTask.category_id) {
      newTask.category_id = categories.value[0].id
    }
  } catch (error) {
    console.error('Error fetching categories:', error)
  }
}

async function fetchDashboardData() {
  isLoading.value = true
  try {
    if (userStore.isAuthenticated) {
      user.name = userStore.userEmail?.split('@')[0] || 'Student'
      user.role = userStore.userRole || 'Student'
    }

    const today = new Date().toISOString().split('T')[0]
    const response = await axios.get(`${API_BASE_URL}/dashboard/${STUDENT_ID.value}/`, { params: { date: today } })
    const data = response.data

    if (data.student_profile) {
      user.name = `${data.student_profile.fname || ''} ${data.student_profile.lname || ''}`.trim() || user.name
      user.role = data.student_profile.role || user.role
      user.details = data.student_profile.profile?.grade ? `Grade ${data.student_profile.profile.grade} • ${data.student_profile.profile.school || ''}` : ''
    }

    if (data.student_profile?.tasks && Array.isArray(data.student_profile.tasks)) {
      const uniqueTasks = new Map()
      data.student_profile.tasks.forEach(task => {
        if (!uniqueTasks.has(task.id)) {
          const isCompleted = checkTaskCompletionStatus(task.id, data.weekly_stats)
          uniqueTasks.set(task.id, {
            id: task.id,
            name: task.name || 'Unnamed Task',
            time: formatTimeFromAPI(task.time) || '12:00',
            duration: task.duration || 30,
            category: task.category?.name || 'Uncategorized',
            category_id: task.category_id || task.category?.id || 1,
            category_name: task.category?.name || 'Uncategorized',
            priority: task.priority?.toUpperCase() || 'MEDIUM',
            notes: task.notes || '',
            days_of_week: task.days_of_week || '1111100',
            snooze: task.snooze || 'NO_SNOOZE',
            start_date: task.start_date,
            completion_status: isCompleted ? 'COMPLETE' : 'INCOMPLETE',
            completed: isCompleted,
            categoryData: task.category,
            duration: task.extras?.duration,
          })
        }
      })
      tasks.value = Array.from(uniqueTasks.values())
    } else {
      tasks.value = []
    }

    weeklyStats.value = data.weekly_stats || {}
    currentMood.value = data.mood || null

  } catch (error) {
    console.error('Error fetching dashboard data:', error)
    tasks.value = []
  } finally {
    isLoading.value = false
  }
}

function checkTaskCompletionStatus(taskId, weeklyStats) {
  if (!weeklyStats?.daily_stats) return false
  for (const day of Object.values(weeklyStats.daily_stats)) {
    if (day.tasks && Array.isArray(day.tasks)) {
      const taskInDay = day.tasks.find(t => t.task_id === taskId)
      if (taskInDay) return taskInDay.completed || false
    }
  }
  return false
}

function formatTimeFromAPI(timeStr) {
  if (!timeStr) return '12:00'
  if (timeStr.match(/^\d{2}:\d{2}:\d{2}$/)) return timeStr.substring(0, 5)
  if (timeStr.match(/^\d{2}:\d{2}$/)) return timeStr
  return timeStr
}

async function addTask() {
  if (!newTask.name.trim()) return
  isAddingTask.value = true
  try {
    const taskData = {
      name: newTask.name,
      time: newTask.time,
      category_id: newTask.category_id,
      priority: newTask.priority.toUpperCase(),
      snooze: newTask.snooze,
      notes: newTask.notes,
      days_of_week: newTask.days_of_week,
      duration: newTask.duration,
    }
    await axios.post(`${API_BASE_URL}/dashboard/tasks/${STUDENT_ID.value}/`, taskData)
    Object.assign(newTask, { name: '', time: '12:00', duration: 30, category_id: categories.value[0]?.id || null, priority: 'Medium', snooze: 'NO_SNOOZE', notes: '', days_of_week: '1111100' })
    await fetchDashboardData()
    updateCharts()
  } catch (error) {
    console.error('Error adding task:', error)
    alert('Failed to add task. Please try again.')
  } finally {
    setTimeout(() => { isAddingTask.value = false }, 100)
  }
}

async function saveNewCategory() {
  if (!newCategory.name.trim() || !newCategory.logo || !newCategory.color) return
  isAddingCategory.value = true
  try {
    const categoryData = { name: newCategory.name.trim(), logo: newCategory.logo, color: newCategory.color }
    await axios.post(`${API_BASE_URL}/categories/${STUDENT_ID.value}`, categoryData)
    Object.assign(newCategory, { name: '', logo: '', color: '' })
    await fetchCategories()
    closeAddCategoryModal()
  } catch (error) {
    console.error('Error adding category:', error)
    alert('Failed to add category. Please try again.')
  } finally {
    isAddingCategory.value = false
  }
}

async function toggleTaskCompletion(task) {
  try {
    const newStatus = task.completed ? 'INCOMPLETE' : 'COMPLETE'
    await axios.patch(`${API_BASE_URL}/dashboard/tasks/${task.id}/`, { completion_status: newStatus, notes: task.notes || '' })
    task.completed = !task.completed
    task.completion_status = newStatus
    updateCharts()
  } catch (error) {
    console.error('Error updating task completion:', error)
    alert('Failed to update task. Please try again.')
  }
}

async function saveTaskChanges() {
  if (!taskToEdit.value || !editableTask.name.trim()) return
  isUpdatingTask.value = true
  try {
    await axios.patch(`${API_BASE_URL}/dashboard/tasks/${taskToEdit.value.id}/`, { name: editableTask.name })
    taskToEdit.value.name = editableTask.name
    closeEditModal()
  } catch (error) {
    console.error('Error updating task:', error)
    alert('Failed to update task. Please try again.')
  } finally {
    isUpdatingTask.value = false
  }
}

async function confirmDeleteTask() {
  if (!taskToDelete.value) return
  isDeletingTask.value = true
  try {
    await axios.delete(`${API_BASE_URL}/dashboard/tasks/${taskToDelete.value.id}/`)
    tasks.value = tasks.value.filter(t => t.id !== taskToDelete.value.id)
    closeDeleteModal()
    updateCharts()
  } catch (error) {
    console.error('Error deleting task:', error)
    alert('Failed to delete task. Please try again.')
  } finally {
    isDeletingTask.value = false
  }
}

async function logMood(moodValue) {
  try {
    await axios.post(`${API_BASE_URL}/dashboard/${STUDENT_ID.value}/mood/`, { mood: moodValue })
    currentMood.value = moodValue
  } catch (error) {
    if (error.response?.status === 400) {
      console.log('Mood already logged for today')
    } else {
      alert('Failed to log mood. Please try again.')
    }
  }
}

function setPomodoro(preset) {
  if (pomodoro.isRunning) return
  pomodoro.minutes = preset.minutes
  pomodoro.seconds = 0
  pomodoro.totalMinutes = preset.minutes
  updatePomodoroDisplay()
}

function adjustTime(minutes) {
  if (pomodoro.isRunning) return
  const newTotal = Math.max(1, Math.min(120, pomodoro.totalMinutes + minutes))
  pomodoro.totalMinutes = newTotal
  pomodoro.minutes = newTotal
  pomodoro.seconds = 0
  updatePomodoroDisplay()
}

function updatePomodoroDisplay() {
  pomodoro.displayTime = `${String(pomodoro.minutes).padStart(2, '0')}:${String(pomodoro.seconds).padStart(2, '0')}`
}

function runPomodoro() {
  if (pomodoro.seconds > 0) {
    pomodoro.seconds--
  } else if (pomodoro.minutes > 0) {
    pomodoro.minutes--
    pomodoro.seconds = 59
  } else {
    clearInterval(pomodoro.timerId)
    pomodoro.isRunning = false
    alert('🎉 Focus session complete!')
  }
  updatePomodoroDisplay()
}

function togglePomodoro() {
  pomodoro.isRunning = !pomodoro.isRunning
  if (pomodoro.isRunning) {
    pomodoro.timerId = setInterval(runPomodoro, 1000)
  } else {
    clearInterval(pomodoro.timerId)
  }
}

function resetPomodoro() {
  clearInterval(pomodoro.timerId)
  pomodoro.isRunning = false
  pomodoro.minutes = pomodoro.totalMinutes
  pomodoro.seconds = 0
  updatePomodoroDisplay()
}

function getCategoryColor(color) {
  if (!color) return '#f3f4f6'
  return color
}

function getCategoryDisplayClass(categoryName) {
  const categoryMap = {
    'Study': 'bg-blue-100 text-blue-800',
    'Health': 'bg-green-100 text-green-800',
    'Chores': 'bg-amber-100 text-amber-800',
    'Fun': 'bg-purple-100 text-purple-800',
    'Finance': 'bg-green-100 text-green-800',
    'Communication': 'bg-blue-100 text-blue-800'
  }
  return categoryMap[categoryName] || 'bg-gray-100 text-gray-800'
}

function formatTaskTime(timeStr) {
  if (!timeStr || timeStr.match(/^\d{2}:\d{2}$/)) return timeStr || '12:00'
  try {
    const date = new Date(`2000-01-01T${timeStr}`)
    return date.toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit' })
  } catch (error) {
    return timeStr
  }
}

function formatPriority(priority) {
  return priority ? priority.charAt(0).toUpperCase() + priority.slice(1).toLowerCase() : 'Medium'
}

function getPriorityClass(priority) {
  const priorityStr = String(priority).toUpperCase()
  if (priorityStr === 'HIGH') return 'text-red-500'
  if (priorityStr === 'MEDIUM') return 'text-amber-500'
  return 'text-gray-500'
}

function getTaskTimelineIcon(task) {
  if (task.completed) return { bg: 'bg-green-500', icon: 'ri-check-line', text: 'text-white' }
  if (task.id === currentTask.value?.id) return { bg: 'bg-primary', icon: 'ri-book-open-line', text: 'text-white' }
  return { bg: 'bg-gray-100', icon: 'ri-time-line', text: 'text-gray-500' }
}

function getTaskCardClass(task) {
  if (task.completed) return 'bg-gray-50 border border-gray-200'
  if (task.id === currentTask.value?.id) return 'bg-white border-2 border-primary shadow-sm'
  return 'bg-white border border-gray-100'
}

function timeToMinutes(timeStr) {
  if (!timeStr) return 0
  try {
    const [time, modifier] = timeStr.split(' ')
    let [hours, minutes] = time.split(':').map(Number)
    if (modifier) {
      if (modifier === 'PM' && hours < 12) hours += 12
      if (modifier === 'AM' && hours === 12) hours = 0
    }
    return hours * 60 + minutes
  } catch (error) {
    return 0
  }
}

function timeToDate(timeStr) {
  if (!timeStr) return new Date()
  try {
    const date = new Date()
    const [time, modifier] = timeStr.split(' ')
    let [hours, minutes] = time.split(':').map(Number)
    if (modifier) {
      if (modifier === 'PM' && hours < 12) hours += 12
      if (modifier === 'AM' && hours === 12) hours = 0
    }
    date.setHours(hours, minutes, 0, 0)
    return date
  } catch (error) {
    return new Date()
  }
}

function openEditModal(task) {
  taskToEdit.value = task
  editableTask.name = task.name
  modals.showEditTask = true
}

function closeEditModal() {
  modals.showEditTask = false
  taskToEdit.value = null
}

function openDeleteModal(task) {
  taskToDelete.value = task
  modals.showDeleteConfirm = true
}

function closeDeleteModal() {
  modals.showDeleteConfirm = false
  taskToDelete.value = null
}

function openAddCategoryModal() {
  Object.assign(newCategory, { name: '', logo: '', color: '' })
  modals.showAddCategory = true
}

function closeAddCategoryModal() {
  modals.showAddCategory = false
}

function handleMoodSelection(mood) {
  if (!currentMood.value) {
    logMood(mood.value)
  }
}

function getMoodById(moodValue) {
  return moods.find(m => m.value === moodValue) || moods[0]
}

const taskCompletionChartEl = ref(null)
const categoryDistributionChartEl = ref(null)
let taskCompletionChart = null
let categoryDistributionChart = null

function initCharts() {
  if (taskCompletionChartEl.value) {
    taskCompletionChart = echarts.init(taskCompletionChartEl.value)
    updateTaskCompletionChart()
  }
  if (categoryDistributionChartEl.value) {
    categoryDistributionChart = echarts.init(categoryDistributionChartEl.value)
    updateCategoryDistributionChart()
  }
}

function updateCharts() {
  updateTaskCompletionChart()
  updateCategoryDistributionChart()
}

function updateTaskCompletionChart() {
  if (!taskCompletionChart || !weeklyStats.value?.daily_stats) return

  const dailyData = Object.entries(weeklyStats.value.daily_stats).map(([day, data]) => ({
    name: day.substring(0, 3),
    value: Math.round(data.completion_rate)
  }))

  const option = {
    title: { text: 'Weekly Progress', textStyle: { fontSize: 14, fontWeight: 'bold' } },
    tooltip: { trigger: 'axis', formatter: '{b}: {c}%' },
    xAxis: {
      type: 'category',
      data: dailyData.map(d => d.name),
      axisLine: { show: false },
      axisTick: { show: false },
      axisLabel: { color: '#6B7280', fontSize: 12 }
    },
    yAxis: {
      type: 'value',
      max: 100,
      axisLine: { show: false },
      axisTick: { show: false },
      splitLine: { show: true, lineStyle: { color: '#f0f0f0' } },
      axisLabel: { color: '#6B7280', fontSize: 12 }
    },
    series: [{
      data: dailyData.map(d => d.value),
      type: 'bar',
      itemStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: '#6366f1' },
          { offset: 1, color: '#8b5cf6' }
        ]),
        borderRadius: [4, 4, 0, 0]
      },
      barWidth: '60%'
    }],
    grid: { left: '3%', right: '4%', bottom: '3%', top: '15%', containLabel: true }
  }
  taskCompletionChart.setOption(option)
}

function updateCategoryDistributionChart() {
  if (!categoryDistributionChart) return
  const categoryCount = {}
  todaysTasks.value.forEach(task => {
    const category = task.category_name || task.category || 'Other'
    categoryCount[category] = (categoryCount[category] || 0) + 1
  })
  const data = Object.entries(categoryCount).map(([name, value]) => ({ name, value }))
  const colors = ['#3B82F6', '#10B981', '#F59E0B', '#8B5CF6', '#EF4444', '#06B6D4', '#F97316']
  const option = {
    title: { text: 'Today\'s Categories', textStyle: { fontSize: 14, fontWeight: 'bold' } },
    tooltip: {
      trigger: 'item',
      formatter: '{b}<br/>{c} tasks ({d}%)'
    },
    legend: {
      orient: 'horizontal',
      bottom: '5%',
      textStyle: { fontSize: 12, color: '#6B7280' }
    },
    series: [{
      type: 'pie',
      radius: ['35%', '65%'],
      center: ['50%', '45%'],
      avoidLabelOverlap: false,
      label: { show: false },
      emphasis: {
        label: {
          show: true,
          fontSize: '12',
          fontWeight: 'bold',
          formatter: '{b}\n{c} tasks'
        },
        itemStyle: { shadowBlur: 10, shadowOffsetX: 0, shadowColor: 'rgba(0, 0, 0, 0.5)' }
      },
      labelLine: { show: false },
      data: data.map((item, index) => ({
        ...item,
        itemStyle: { color: colors[index % colors.length] }
      })),
      itemStyle: { borderRadius: 4, borderColor: '#fff', borderWidth: 2 }
    }]
  }
  categoryDistributionChart.setOption(option)
}

function resizeCharts() {
  if (taskCompletionChart) taskCompletionChart.resize()
  if (categoryDistributionChart) categoryDistributionChart.resize()
}

async function logout() {
  await userStore.logout()
  router.push('/')
}
</script>
