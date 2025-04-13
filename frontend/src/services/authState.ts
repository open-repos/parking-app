// services/authState.ts
import { ref } from 'vue';

export const isAuthenticated = ref<boolean>(
  !!localStorage.getItem('authToken')
);
