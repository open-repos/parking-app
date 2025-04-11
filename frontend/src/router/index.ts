import { createRouter, createWebHistory } from 'vue-router';
import DefaultLayout from '@/layout/DefaultLayout.vue';

import LoginPage from '@/views/LoginPage.vue';
import RegisterPage from '@/views/RegisterPage.vue';
import DashboardPage from '@/views/DashboardPage.vue';
import ReservationForm from '@/views/ReservationForm.vue';

const routes = [
  {
    path: '/',
    component: DefaultLayout,
    children: [
      { path: '', redirect: '/dashboard' },
      { path: 'login', component: LoginPage, name: 'Login' },
      { path: 'register', component: RegisterPage, name: 'Register' },
      { path: 'dashboard', component: DashboardPage, name: 'Dashboard' },
      { path: 'reservation', name: 'Reservation', component: ReservationForm },
    ],
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
