import { apiFetch } from './api';

export const AuthService = {
  async login(email: string, password: string): Promise<string | null> {
    try {
      const data = await apiFetch<{ key: string }>(
        '/api/auth/login/',
        {
          method: 'POST',
          body: JSON.stringify({ email: email, password: password }),
        },
        false
      );
      console.log('✅ Login réussi :', data);
      if (data.key) {
        localStorage.setItem('authToken', data.key);

        const user = await apiFetch<{ id: string; email: string }>(
          '/api/auth/user/'
        );
        localStorage.setItem('authUser', JSON.stringify(user));
        return data.key;
      }

      return null;
    } catch (error) {
      console.error('❌ Erreur de login :', error);
      return null;
    }
  },

  getUser(): { id: string; email: string } | null {
    const raw = localStorage.getItem('authUser');
    return raw ? JSON.parse(raw) : null;
  },

  logout(): void {
    localStorage.removeItem('authToken');
  },

  getToken(): string | null {
    return localStorage.getItem('authToken');
  },

  isAuthenticated(): boolean {
    return !!localStorage.getItem('authToken');
  },
};
