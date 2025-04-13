import { createRouter, createWebHistory } from 'vue-router';
import DefaultLayout from '@/layout/DefaultLayout.vue';

import LoginPage from '@/views/LoginPage.vue';
import RegisterPage from '@/views/RegisterPage.vue';
import DashboardPage from '@/views/DashboardPage.vue';
import ReservationForm from '@/views/ReservationForm.vue';
import NotFoundPage from '@/views/NotFoundPage.vue';

import { AuthService } from '@/services/authService';

const routes = [
  {
    path: '/',
    component: DefaultLayout,
    children: [
      { path: '', redirect: '/dashboard' },
      {
        path: 'login',
        component: LoginPage,
        name: 'Connexion',
        meta: { guestOnly: true },
      },
      {
        path: 'register',
        component: RegisterPage,
        name: "S'enregistrer",
        meta: { guestOnly: true },
      },
      {
        path: 'dashboard',
        component: DashboardPage,
        name: 'Dashboard',
        meta: { requiresAuth: true },
      },
      {
        path: 'reservation',
        name: 'Réservation',
        component: ReservationForm,
        meta: { requiresAuth: true },
      },
    ],
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: NotFoundPage,
    meta: { showInNav: false },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, from, next) => {
  const isAuthenticated = AuthService.isAuthenticated();

  if (to.meta.requiresAuth && !isAuthenticated) {
    return next({ name: 'Login' });
  }
  if (to.meta.guestOnly && isAuthenticated) {
    return next({ name: 'Dashboard' });
  }

  return next();
});

export default router;
