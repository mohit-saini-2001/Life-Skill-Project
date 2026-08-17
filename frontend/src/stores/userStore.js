import { defineStore } from 'pinia'
import axios from 'axios'

axios.defaults.withCredentials=true

export const useUserStore = defineStore('user', {
  state: () => ({
    /** @type {{
      id: number | null,
      email: string | null,
      fname: string | null,
      lname: string | null,
      role: 'student' | 'parent' | 'admin' | null
    }} */
    user: null,
    /** @type {boolean} */
    isAuthenticated: false,
    /** @type {boolean} */
    isLoading: false,
    /** @type {string | null} */
    error: null,
  }),

  getters: {
    /**
     * @returns {string | null}
     */
    userEmail: (state) => state.user?.email || null,

    /**
     * @returns {string | null}
     */
    userRole: (state) => state.user?.role || null,

    /**
     * @returns {number | null}
     */
    userId: (state) => state.user?.id || null,

    /**
     * @returns {boolean}
     */
    isStudent: (state) => state.user?.role === 'student',

    /**
     * @returns {boolean}
     */
    isParent: (state) => state.user?.role === 'parent',

    /**
     * @returns {boolean}
     */
    isAdmin: (state) => state.user?.role === 'admin',
  },

  actions: {
    /**
     * @param {string} email
     * @param {string} password
     */
    async login(email, password) {
      this.isLoading = true
      this.error = null

      try {
        const response = await axios.post(
          '/api/auth/login',
          { email, password },
          {
            headers: { 'Content-Type': 'application/json' },
          },
        )

        const userData = response.data.user

        this.user = {
          id: userData.id,
          email: userData.email,
          fname: userData.fname,
          lname: userData.lname,
          role: userData.role,
        }

        this.isAuthenticated = true

        return {
          success: true,
          data: userData,
          redirectPath: this.getRedirectPath(),
        }
      } catch (error) {
        let errorMessage = 'An unexpected error occurred. Please try again.'

        if (error.response?.data?.message) {
          errorMessage = error.response.data.message
        } else if (error.request) {
          errorMessage = 'Network error. Please check your connection and try again.'
        }

        this.error = errorMessage

        return {
          success: false,
          error: errorMessage,
        }
      } finally {
        this.isLoading = false
      }
    },

    /**
     * @returns {Promise<{ success: boolean, message?: string, error?: string }>}
     */
    async logout() {
      this.isLoading = true
      this.error = null

      try {
        const response = await axios.post(
          '/api/auth/logout',
          {},
          {
            headers: { 'Content-Type': 'application/json' },
            withCredentials: true,
          },
        )

        if (response.data.success || response.status === 200) {
          this.$reset()
          return {
            success: true,
            message: response.data.message || 'Logged out successfully',
          }
        } else {
          throw new Error(response.data.message || 'Logout failed')
        }
      } catch (error) {
        const errorMessage = error.response?.data?.message || error.message || 'Logout failed'
        this.error = errorMessage

        return {
          success: false,
          error: errorMessage,
        }
      } finally {
        this.isLoading = false
      }
    },

    /**
     * @param {Object} userData - User data from API response
     */
    setUser(userData) {
      this.user = {
        id: userData.id,
        email: userData.email,
        fname: userData.fname,
        lname: userData.lname,
        role: userData.role,
      }
      this.isAuthenticated = true
      this.error = null
    },

    /**
     * Clear user data and authentication state
     */
    clearUser() {
      this.$reset()
    },

    /**
     * @returns {string} - Redirect path based on user role
     */
    getRedirectPath() {
      if (!this.user?.role) return '/dashboard'

      switch (this.user.role) {
        case 'student':
          return '/dashboard/student'
        case 'parent':
          return '/dashboard/parent'
        case 'admin':
          return '/dashboard/admin'
        default:
          return '/dashboard'
      }
    },

    /**
     * Update user profile information
     * @param {Object} updatedData - Updated user data
     */
    async updateProfile(updatedData) {
      this.isLoading = true
      this.error = null

      try {
        const response = await axios.put('/api/auth/profile', updatedData, {
          headers: { 'Content-Type': 'application/json' },
        })

        const userData = response.data.user
        // Only update the stored fields
        this.user = {
          id: userData.id || this.user.id,
          email: userData.email || this.user.email,
          fname: userData.fname || this.user.fname,
          lname: userData.lname || this.user.lname,
          role: userData.role || this.user.role,
        }

        return {
          success: true,
          data: userData,
        }
      } catch (error) {
        const errorMessage = error.response?.data?.message || 'Failed to update profile'
        this.error = errorMessage

        return {
          success: false,
          error: errorMessage,
        }
      } finally {
        this.isLoading = false
      }
    },

    /**
     * Check if user session is still valid
     */
    async checkAuth() {
      if (!this.isAuthenticated) return false

      try {
        const response = await axios.get('/api/auth/me')
        const userData = response.data.user
        this.setUser(userData)
        return true
      } catch (error) {
        this.clearUser()
        return false
      }
    },
  },

  persist: true,
})
