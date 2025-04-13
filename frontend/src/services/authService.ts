import { apiFetch } from './api';
import type { AuthLoginResponse, AuthUser } from '@/types/models';
import { isAuthenticated } from './authState';

export const AuthService = {
  async login(email: string, password: string): Promise<string | null> {
    try {
      const data = await apiFetch<AuthLoginResponse>(
        '/auth/login/',
        {
          method: 'POST',
          body: JSON.stringify({ email, password }),
        },
        false
      );

      isAuthenticated.value = true;

      if (data.key) {
        localStorage.setItem('authToken', data.key);

        const user = await apiFetch<AuthUser>('/auth/user/');
        localStorage.setItem('authUser', JSON.stringify(user));

        return data.key;
      }

      return null;
    } catch (error) {
      isAuthenticated.value = false;
      console.error('❌ Erreur de login :', error);
      return null;
    }
  },

  logout(): void {
    localStorage.removeItem('authToken');
    localStorage.removeItem('authUser');
    isAuthenticated.value = false;
  },
  getToken(): string | null {
    return localStorage.getItem('authToken');
  },
  getUser(): any | null {
    const raw = localStorage.getItem('authUser');
    return raw ? JSON.parse(raw) : null;
  },
  loginSuccess(token: string, user: any): void {
    localStorage.setItem('authToken', token);
    localStorage.setItem('authUser', JSON.stringify(user));
    isAuthenticated.value = true;
  },
  isAuthenticated(): boolean {
    return isAuthenticated.value;
  },
};
