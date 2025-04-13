import { apiFetch } from './api';
import type { AuthLoginResponse, AuthUser } from '@/types/models';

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

      console.log('✅ Login réussi :', data);

      if (data.key) {
        localStorage.setItem('authToken', data.key);

        const user = await apiFetch<AuthUser>('/auth/user/');
        localStorage.setItem('authUser', JSON.stringify(user));

        return data.key;
      }

      return null;
    } catch (error) {
      console.error('❌ Erreur de login :', error);
      return null;
    }
  },

  getUser(): AuthUser | null {
    const raw = localStorage.getItem('authUser');
    return raw ? (JSON.parse(raw) as AuthUser) : null;
  },

  logout(): void {
    localStorage.removeItem('authToken');
    localStorage.removeItem('authUser');
  },

  getToken(): string | null {
    return localStorage.getItem('authToken');
  },

  isAuthenticated(): boolean {
    return !!localStorage.getItem('authToken');
  },
};
