import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '../views/LoginView.vue'
import { useUserStore } from '@/stores/userStore'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'login',
      component: LoginView,
    },
    {
      path: '/register',
      name: 'register',
      component: () => import('../views/RegisterView.vue'),
    },
    {
      path: '/dashboard/student',
      name: 'student',
      component: () => import('../views/StudentView.vue'),
      meta: { requiresAuth: true, requiredRole: ["student"] },
    },
    {
      path: '/dashboard/parent',
      name: 'parent',
      component: () => import('../views/ParentView.vue'),
      meta: { requiresAuth: true, requiredRole: ["parent"] },
    },
    {
      path: '/lesson/:courseType',
      name: 'lesson_overview',
      component: () => import('../views/Financial.vue'),
      props: true,
      meta: { requiresAuth: true, requiredRole: ["student"] },
    },
    {
      path: '/lesson/:courseType/:lessonId',
      name: 'lesson_content',
      component: () => import('../views/lessonContent.vue'),
      props: true,
      meta: { requiresAuth: true, requiredRole: ["student"] },

    },
    {
      path: '/403',
      name: 'Unauthorized',
      component : () => import('../views/403.vue'),
    },
  ],
})

router.beforeEach((to, from, next) => {
  const authStore = useUserStore();
  const requiresAuth = to.matched.some((record) => record.meta.requiresAuth);
  const requiredRoles = to.meta.requiredRole || [];
  const userRole = authStore.userRole;
  if (requiresAuth) {
    if (!authStore.isAuthenticated) {
      next({ name: "Unauthorized" });
      return;
    }

    if (requiredRoles.length > 0 && !requiredRoles.includes(userRole)) {
      next({ name: "Unauthorized" });
      return;
    }
  }

  next();
});

export default router
