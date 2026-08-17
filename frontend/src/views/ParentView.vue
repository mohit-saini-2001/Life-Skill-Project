<template>
  <div class="min-h-screen flex flex-col">
    <ProfileHeader
      :name="user.name"
      :role="user.role"
      :details="user.details"
      :profile-picture="user.profilePicture"
      :show-link-controls="true"
      :linked-students="linkedStudents"
      @logout="logout"
      @open-link-modal="openLinkModal"
      @open-unlink-modal="openUnlinkModal"
    />
    <main class="flex-1 px-6 py-6">
      <div class="mb-6">
        <h2 class="text-2xl font-bold">Parent Dashboard</h2>
        <p class="text-gray-500">{{ formattedDate }}</p>
      </div>

      <div class="grid grid-cols-3 gap-4 mb-6">
        <div class="bg-white rounded-lg shadow-sm p-5">
          <div class="flex items-center justify-between mb-3">
            <div class="w-12 h-12 rounded-full bg-green-100 flex items-center justify-center">
              <i class="ri-check-double-line text-green-500 text-xl"></i>
            </div>
            <span class="text-3xl font-bold text-green-500">{{ overview.taskCompletion.percentage }}%</span>
          </div>
          <h3 class="font-medium">Task Completion</h3>
          <p class="text-sm text-gray-500">{{ overview.taskCompletion.details }}</p>
        </div>
        <div class="bg-white rounded-lg shadow-sm p-5">
          <div class="flex items-center justify-between mb-3">
            <div class="w-12 h-12 rounded-full bg-amber-100 flex items-center justify-center">
              <i class="ri-book-open-line text-amber-500 text-xl"></i>
            </div>
            <span class="text-3xl font-bold text-amber-500">{{ overview.activeModules.count }}</span>
          </div>
          <h3 class="font-medium">Active Modules</h3>
          <p class="text-sm text-gray-500">{{ overview.activeModules.progress }}% overall progress</p>
        </div>
        <div class="bg-white rounded-lg shadow-sm p-5">
          <div class="flex items-center justify-between mb-3">
            <div class="w-12 h-12 rounded-full bg-purple-100 flex items-center justify-center">
              <i class="ri-emotion-happy-line text-purple-500 text-xl"></i>
            </div>
            <span class="text-3xl font-bold text-purple-500">{{ overview.mood.status }}</span>
          </div>
          <h3 class="font-medium">Mood Today</h3>
          <p class="text-sm text-gray-500">{{ overview.mood.comparison }}</p>
        </div>
      </div>

      <div class="grid grid-cols-3 gap-6 mb-6">
        <div class="col-span-2 bg-white rounded-lg shadow-sm p-5">
          <div class="flex justify-between items-center mb-4">
            <h3 class="font-semibold">Weekly Progress</h3>
          </div>
          <div ref="weeklyProgressChartEl" class="h-72"></div>
        </div>
        <div class="bg-white rounded-lg shadow-sm p-5">
          <div class="flex justify-between items-center mb-4">
            <h3 class="font-semibold">Today's Tasks</h3>
          </div>
          <div class="space-y-4" v-if="todayTasks.length > 0">
            <div v-for="task in todayTasks" :key="task.task_id" class="border border-gray-100 rounded-lg p-3 hover:shadow-md transition-shadow">
              <div class="flex items-center justify-between mb-2">
                <span class="font-medium">{{ task.task_name }}</span>
                <span class="text-xs px-2 py-0.5 rounded-full" :class="getPriorityClass(task.priority)">{{ task.priority }}</span>
              </div>
              <div class="flex justify-between items-center">
                <div class="flex items-center">
                  <i class="ri-time-line text-gray-400 mr-1"></i>
                  <span class="text-xs text-gray-500">{{ task.date || new Date().toISOString().split('T')[0] }}</span>
                </div>
                <span class="text-xs px-2 py-1 rounded-full" :class="task.completed ? 'bg-green-100 text-green-600' : 'bg-gray-100 text-gray-600'">
                  {{ task.completed ? 'Completed' : 'Pending' }}
                </span>
              </div>
            </div>
          </div>
          <div v-else class="text-center py-8 text-gray-500">
            <i class="ri-task-line text-2xl mb-2"></i>
            <p class="text-sm">No tasks for today</p>
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 gap-6 mb-6">
        <div class="bg-white rounded-lg shadow-sm p-5">
          <div class="flex justify-between items-center mb-4">
            <h3 class="font-semibold">Learning Modules Progress</h3>
          </div>
          <div class="grid grid-cols-2 gap-4" v-if="learningModules.length > 0">
            <div v-for="module in learningModules" :key="module.id" class="border border-gray-100 rounded-lg p-4 hover:shadow-md transition-shadow">
              <div class="flex items-center">
                <div class="w-12 h-12 rounded-lg flex items-center justify-center mr-4" :class="module.iconBg">
                  <i :class="[module.icon, module.iconColor, 'text-2xl']"></i>
                </div>
                <div class="flex-1">
                  <div class="flex justify-between items-center">
                    <h4 class="font-medium">{{ module.name }}</h4>
                    <span class="text-sm font-medium" :class="module.iconColor">{{ module.progress }}%</span>
                  </div>
                  <div class="w-full h-2 bg-gray-100 rounded-full overflow-hidden mt-2">
                    <div class="h-full rounded-full" :class="module.progressBg" :style="{ width: module.progress + '%' }"></div>
                  </div>
                  <div class="flex justify-between mt-2">
                    <span class="text-xs text-gray-500">{{ module.completedLessons }}/{{ module.totalLessons }} lessons</span>
                    <span class="text-xs text-gray-500">{{ module.status }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div v-else class="text-center py-8 text-gray-500">
            <i class="ri-book-open-line text-2xl mb-2"></i>
            <p class="text-sm">No active learning modules</p>
          </div>
        </div>
      </div>
    </main>

    <div v-if="modals.showLink" class="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-white rounded-xl shadow-2xl max-w-md w-full mx-4 transform transition-all">
        <div class="border-b border-gray-100 px-6 py-4">
          <div class="flex items-center justify-between">
            <div class="flex items-center space-x-3">
              <div class="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
                <i class="ri-link text-blue-600 text-lg"></i>
              </div>
              <div>
                <h3 class="text-lg font-semibold text-gray-900">Link Student Account</h3>
                <p class="text-sm text-gray-500">Connect with your child's learning progress</p>
              </div>
            </div>
            <button @click="closeLinkModal" class="text-gray-400 hover:text-gray-600 transition-colors">
              <i class="ri-close-line text-xl"></i>
            </button>
          </div>
        </div>

        <div class="px-6 py-4">
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Student Email Address</label>
              <div class="relative">
                <input
                  v-model="linkForm.email"
                  type="email"
                  placeholder="student@example.com"
                  class="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all"
                />
                <i class="ri-mail-line absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400"></i>
              </div>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Student Password</label>
              <div class="relative">
                <input
                  v-model="linkForm.password"
                  type="password"
                  placeholder="Enter student's password"
                  class="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all"
                />
                <i class="ri-lock-line absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400"></i>
              </div>
            </div>

            <div v-if="linkForm.error" class="bg-red-50 border border-red-200 rounded-lg p-3">
              <div class="flex items-center space-x-2">
                <i class="ri-error-warning-line text-red-500"></i>
                <p class="text-sm text-red-700">{{ linkForm.error }}</p>
              </div>
            </div>
          </div>
        </div>

        <div class="border-t border-gray-100 px-6 py-4 bg-gray-50 rounded-b-xl">
          <div class="flex justify-end space-x-3">
            <button
              @click="closeLinkModal"
              class="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
            >
              Cancel
            </button>
            <button
              @click="submitLinkStudent"
              :disabled="linkForm.loading || !linkForm.email || !linkForm.password"
              class="px-4 py-2 text-sm font-medium text-white bg-blue-600 border border-transparent rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors flex items-center space-x-2"
            >
              <i v-if="linkForm.loading" class="ri-loader-4-line animate-spin"></i>
              <i v-else class="ri-link"></i>
              <span>{{ linkForm.loading ? 'Linking...' : 'Link Student' }}</span>
            </button>
          </div>
        </div>
      </div>
    </div>

    <div v-if="modals.showUnlink" class="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-white rounded-xl shadow-2xl max-w-md w-full mx-4 transform transition-all">
        <div class="border-b border-gray-100 px-6 py-4">
          <div class="flex items-center justify-between">
            <div class="flex items-center space-x-3">
              <div class="w-10 h-10 bg-red-100 rounded-lg flex items-center justify-center">
                <i class="ri-unlink text-red-600 text-lg"></i>
              </div>
              <div>
                <h3 class="text-lg font-semibold text-gray-900">Unlink Student Account</h3>
                <p class="text-sm text-gray-500">Remove connection to student's account</p>
              </div>
            </div>
            <button @click="closeUnlinkModal" class="text-gray-400 hover:text-gray-600 transition-colors">
              <i class="ri-close-line text-xl"></i>
            </button>
          </div>
        </div>

        <div class="px-6 py-4">
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Select Student</label>
              <div class="relative">
                <select
                  v-model="unlinkForm.selectedStudent"
                  class="w-full pl-10 pr-10 py-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-red-500 focus:border-transparent outline-none appearance-none bg-white transition-all"
                >
                  <option value="">Choose a student to unlink</option>
                  <option v-for="student in linkedStudents" :key="student.id" :value="student">
                    {{ student.name }}
                  </option>
                </select>
                <i class="ri-user-line absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400"></i>
                <i class="ri-arrow-down-s-line absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 pointer-events-none"></i>
              </div>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Your Password</label>
              <div class="relative">
                <input
                  v-model="unlinkForm.password"
                  type="password"
                  placeholder="Enter your password to confirm"
                  class="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-red-500 focus:border-transparent outline-none transition-all"
                />
                <i class="ri-lock-line absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400"></i>
              </div>
            </div>

            <div v-if="unlinkForm.error" class="bg-red-50 border border-red-200 rounded-lg p-3">
              <div class="flex items-center space-x-2">
                <i class="ri-error-warning-line text-red-500"></i>
                <p class="text-sm text-red-700">{{ unlinkForm.error }}</p>
              </div>
            </div>

            <div class="bg-amber-50 border border-amber-200 rounded-lg p-3">
              <div class="flex items-start space-x-2">
                <i class="ri-alert-line text-amber-500 mt-0.5"></i>
                <div>
                  <p class="text-sm text-amber-800 font-medium">Warning</p>
                  <p class="text-xs text-amber-700">This action cannot be undone. You will lose access to this student's progress data.</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="border-t border-gray-100 px-6 py-4 bg-gray-50 rounded-b-xl">
          <div class="flex justify-end space-x-3">
            <button
              @click="closeUnlinkModal"
              class="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
            >
              Cancel
            </button>
            <button
              @click="submitUnlinkStudent"
              :disabled="unlinkForm.loading || !unlinkForm.selectedStudent || !unlinkForm.password"
              class="px-4 py-2 text-sm font-medium text-white bg-red-600 border border-transparent rounded-lg hover:bg-red-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors flex items-center space-x-2"
            >
              <i v-if="unlinkForm.loading" class="ri-loader-4-line animate-spin"></i>
              <i v-else class="ri-unlink"></i>
              <span>{{ unlinkForm.loading ? 'Unlinking...' : 'Unlink Student' }}</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, onUnmounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import * as echarts from 'echarts'
import ProfileHeader from '../components/ProfileHeader.vue'
import { useUserStore } from '@/stores/userStore'
import { useCourseStore } from '@/stores/course'
import axios from 'axios'
import CryptoJS from 'crypto-js'

const API_BASE_URL = '/api/parent'
const userStore = useUserStore()
const courseStore = useCourseStore()
const router = useRouter()
const PARENT_ID = computed(() => userStore.userId)

const user = reactive({ name: '', role: 'Parent', details: '', profilePicture: '' })

const firstName = computed(() => userStore.user?.fname || '')
const lastName = computed(() => userStore.user?.lname || '')
const modals = reactive({ showLink: false, showUnlink: false })
const linkedStudents = ref([])
const learningModules = ref([])

const linkForm = reactive({ email: '', password: '', loading: false, error: null })
const unlinkForm = reactive({ selectedStudent: '', password: '', loading: false, error: null })

const overview = reactive({
  taskCompletion: { percentage: 0, details: '0 of 0 tasks completed' },
  activeModules: { count: 0, progress: 0 },
  mood: { status: 'Neutral', comparison: 'No data available' }
})

const weeklyProgressData = reactive({
  categories: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
  tasks: [0,0,0,0,0,0,0],
  learning: [0,0,0,0,0,0,0]
})

let weeklyProgressChart = null
const weeklyProgressChartEl = ref(null)

const formattedDate = computed(() => new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' }))

const todayTasks = computed(() => {
  const todayIndex = new Date().getDay()
  const adjustedIndex = todayIndex === 0 ? 6 : todayIndex - 1
  const dayNames = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
  const todayName = dayNames[adjustedIndex]

  if (linkedStudents.value.length > 0) {
    const studentData = linkedStudents.value[0].data
    const todayData = studentData.weekly_stats?.daily_stats?.[todayName]
    return todayData?.tasks || []
  }

  return []
})

onMounted(async () => {
  if (!userStore.isAuthenticated) {
    router.push('/')
    return
  }
  await fetchDashboardData()
  initCharts()
  window.addEventListener('resize', resizeCharts)

  if (userStore.userEmail) {
    const hash = CryptoJS.SHA256(userStore.userEmail.trim().toLowerCase()).toString(CryptoJS.enc.Hex)
    user.profilePicture = `https://0.gravatar.com/avatar/${hash}`
  }

  user.name = `${firstName.value} ${lastName.value}`.trim() || userStore.userEmail?.split('@')[0] || 'Parent'
})

onUnmounted(() => {
  window.removeEventListener('resize', resizeCharts)
  if (weeklyProgressChart) weeklyProgressChart.dispose()
})



function updateOverviewData() {
  const todayIndex = new Date().getDay()
  const adjustedIndex = todayIndex === 0 ? 6 : todayIndex - 1
  const todayCompleted = weeklyProgressData.tasks[adjustedIndex] || 0
  const todayExpected = weeklyProgressData.learning[adjustedIndex] || 0

  overview.taskCompletion.percentage = todayExpected > 0 ? Math.round((todayCompleted / todayExpected) * 100) : 0
  overview.taskCompletion.details = `${todayCompleted} of ${todayExpected} tasks completed today`

  overview.activeModules.count = learningModules.value.length || 0
  if (learningModules.value.length > 0) {
    const totalProgress = learningModules.value.reduce((sum, module) => sum + (module.progress || 0), 0)
    overview.activeModules.progress = Math.round(totalProgress / learningModules.value.length)
  } else {
    overview.activeModules.progress = 0
  }

  if (linkedStudents.value.length > 0) {
    overview.mood.status = linkedStudents.value[0].data.mood || 'Neutral'
    overview.mood.comparison = 'Current mood status'
  }
}

async function fetchDashboardData() {
  try {
    const response = await axios.get(`${API_BASE_URL}/dashboard/${PARENT_ID.value}/`)
    const data = response.data
    if (Array.isArray(data) && data.length > 1) {
      linkedStudents.value = []
      const parentData = data[0].parent_profile
      const childrenIds = parentData.children || []

      for (let i = 1; i < data.length; i++) {
        const studentEntry = data[i]
        const studentName = Object.keys(studentEntry)[0]
        const studentData = studentEntry[studentName]
        const studentId = childrenIds[i-1] || i

        linkedStudents.value.push({
          id: studentId,
          name: studentName,
          email: studentData.student_email,
          data: studentData
        })
      }
      if (linkedStudents.value.length > 0) {
        const firstStudent = linkedStudents.value[0]
        updateWeeklyProgressData(firstStudent.data)
        updateLearningModulesFromCourseStore(firstStudent.id)
        updateOverviewData()
      }
    }
  } catch (error) {
    console.error('Error fetching dashboard data:', error)
  }
}

function updateLearningModulesFromCourseStore(studentId) {
  learningModules.value = []
  const courseTypes = ['financial', 'communication']

  let courseData = {}
  try {
    courseData = JSON.parse(localStorage.getItem('course') || '{}')
  } catch (e) {
    courseData = {}
  }

  courseTypes.forEach(courseType => {
    const config = courseStore.getCourseConfig(courseType)
    if (!config) return

    const userCourseData = courseData.userCourseData?.[studentId]?.[courseType]

    if (!userCourseData) {
      learningModules.value.push({
        id: courseType,
        name: config.title,
        progress: 0,
        completedLessons: 0,
        totalLessons: config.lessons.length,
        status: 'Not Started',
        icon: config.icon,
        iconColor: config.iconColor,
        iconBg: config.iconBg,
        progressBg: config.iconColor.replace('text-', 'bg-').replace('-500', '-500')
      })
      return
    }

    const lessons = userCourseData.lessons || []
    const completedCount = lessons.filter(l => l.status === 'completed').length
    const totalProgress = lessons.reduce((sum, lesson) => sum + (lesson.progress || 0), 0)
    const avgProgress = lessons.length > 0 ? Math.round(totalProgress / lessons.length) : 0

    let status = 'Not Started'
    if (completedCount === lessons.length && lessons.length > 0) status = 'Completed'
    else if (completedCount > 0 || lessons.some(l => l.status === 'in-progress' || l.status === 'unlocked')) status = 'In Progress'

    learningModules.value.push({
      id: courseType,
      name: config.title,
      progress: avgProgress,
      completedLessons: completedCount,
      totalLessons: lessons.length,
      status: status,
      icon: config.icon,
      iconColor: config.iconColor,
      iconBg: config.iconBg,
      progressBg: config.iconColor.replace('text-', 'bg-').replace('-500', '-500')
    })
  })

  updateOverviewData()
}

function updateWeeklyProgressData(studentData) {
  if (studentData.weekly_stats) {
    const dayOrder = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

    weeklyProgressData.tasks = dayOrder.map(day => {
      const dayData = studentData.weekly_stats.daily_stats?.[day]
      return dayData ? dayData.completed_tasks : 0
    })
    weeklyProgressData.learning = dayOrder.map(day => {
      const dayData = studentData.weekly_stats.daily_stats?.[day]
      return dayData ? dayData.expected_tasks : 0
    })
  }
}

function getPriorityClass(priority) {
  const priorityMap = {
    'high': 'bg-red-100 text-red-600',
    'medium': 'bg-amber-100 text-amber-600',
    'low': 'bg-green-100 text-green-600'
  }
  return priorityMap[priority?.toLowerCase()] || 'bg-gray-100 text-gray-600'
}

function openLinkModal() {
  modals.showLink = true
  Object.assign(linkForm, { email: '', password: '', loading: false, error: null })
}

function closeLinkModal() {
  modals.showLink = false
}

async function submitLinkStudent() {
  if (!linkForm.email || !linkForm.password) {
    linkForm.error = 'Email and password required'
    return
  }
  linkForm.loading = true
  linkForm.error = null

  try {
    const response = await axios.post(`${API_BASE_URL}/dashboard/${PARENT_ID.value}/link/students`, {
      email: linkForm.email,
      password: linkForm.password
    })
    alert(response.data?.message || 'Student linked successfully')
    await fetchDashboardData()
    closeLinkModal()
  } catch (error) {
    linkForm.error = error.response?.data?.message || 'Link failed'
  } finally {
    linkForm.loading = false
  }
}

function openUnlinkModal() {
  modals.showUnlink = true
  Object.assign(unlinkForm, { selectedStudent: '', password: '', loading: false, error: null })
}

function closeUnlinkModal() {
  modals.showUnlink = false
}

async function submitUnlinkStudent() {
  if (!unlinkForm.selectedStudent || !unlinkForm.password) {
    unlinkForm.error = 'Please select a student and enter your password'
    return
  }
  unlinkForm.loading = true
  unlinkForm.error = null

  try {
    const response = await axios.delete(`${API_BASE_URL}/dashboard/${PARENT_ID.value}/unlink/students`, {
      data: {
        email: unlinkForm.selectedStudent.email,
        password: unlinkForm.password
      }
    })
    alert(response.data?.message || 'Student unlinked successfully')
    await fetchDashboardData()
    closeUnlinkModal()
  } catch (error) {
    unlinkForm.error = error.response?.data?.message || 'Unlink failed'
  } finally {
    unlinkForm.loading = false
  }
}

function initCharts() {
  if (weeklyProgressChartEl.value) {
    weeklyProgressChart = echarts.init(weeklyProgressChartEl.value)
    updateWeeklyProgressChart()
  }
}

function updateWeeklyProgressChart() {
  if (!weeklyProgressChart) return

  const option = {
    tooltip: { trigger: 'axis' },
    legend: { data: ['Completed Tasks', 'Learning Progress'], bottom: '0%', left: 'center' },
    grid: { top: 10, left: 10, right: 10, bottom: 30, containLabel: true },
    xAxis: { type: 'category', data: weeklyProgressData.categories },
    yAxis: { type: 'value' },
    series: [
      {
        name: 'Completed Tasks',
        type: 'bar',
        data: weeklyProgressData.tasks,
        itemStyle: { color: '#57B5E7', borderRadius: 4 }
      },
      {
        name: 'Learning Progress',
        type: 'line',
        data: weeklyProgressData.learning,
        smooth: true,
        lineStyle: { width: 3, color: '#FBBF72' }
      }
    ]
  }
  weeklyProgressChart.setOption(option)
}

function resizeCharts() {
  if (weeklyProgressChart) weeklyProgressChart.resize()
}

async function logout() {
  await userStore.logout()
  router.push('/')
}
</script>
