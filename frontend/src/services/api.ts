import { API_BASE_URL } from '../config';
import { AuthService } from './authService';

export class ApiError extends Error {
  status: number;
  details?: Record<string, string[]>;

  constructor(
    message: string,
    status: number,
    details?: Record<string, string[]>
  ) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
    this.details = details;
  }
}

export async function apiFetch<T>(
  endpoint: string,
  options: RequestInit = {},
  includeAuthHeader: boolean = true
): Promise<T> {
  let res: Response | null = null;
  const token = includeAuthHeader ? AuthService.getToken() : null;
  const headers = {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Token ${token}` } : {}),
    ...(options.headers || {}),
  };
  try {
    res = await fetch(`${API_BASE_URL}${endpoint}`, {
      ...options,
      headers,
    });

    const contentType = res.headers.get('Content-Type') || '';

    if (!res.ok) {
      let message = `HTTP ${res.status}`;
      let details: Record<string, string[]> | undefined = undefined;

      try {
        if (contentType.includes('application/json')) {
          const errorBody = await res.json();
          details = errorBody;
          message = errorBody.detail || message;
        } else {
          message = await res.text();
        }
      } catch (parseError) {
        console.warn('❗ Erreur de parsing JSON :', parseError);
      }

      // ✅ Propagation précise avec détails si dispo
      throw new ApiError(message, res.status, details);
    }

    if (contentType.includes('application/json')) {
      return await res.json();
    } else {
      return (await res.text()) as unknown as T;
    }
  } catch (error) {
    console.error('❌ Erreur dans apiFetch:', error);

    // ✅ Propagation directe si c'est déjà une ApiError
    if (error instanceof ApiError) {
      throw error;
    }

    // ✅ Sinon cas erreur réseau (ex: fetch bloqué)
    if (res === null) {
      throw new ApiError('Erreur réseau ou serveur injoignable', 0, {
        error_server: ['Impossible de contacter le serveur.'],
      });
    }

    // ✅ Fallback générique
    throw new ApiError('Erreur inattendue.', res.status || 0, {
      error_server: ['Une erreur inconnue est survenue.'],
    });
  }
}

export async function fetchSpotsForLot(
  queryParams: Record<string, string> = {}
): Promise<any[]> {
  try {
    const query = new URLSearchParams(queryParams).toString();
    const url = `/api/parkingspots/?${query}`;
    const spots = await apiFetch<any[]>(url);
    return spots;
  } catch (e) {
    console.error(`❌ Erreur chargement places`, e);
    return [];
  }
}

export async function fetchReservations(
  queryParams: Record<string, string> = {}
): Promise<any[]> {
  try {
    const query = new URLSearchParams(queryParams).toString();
    const url = `/api/reservations/?${query}`;
    const res = await apiFetch<any[]>(url);
    return res;
  } catch (e) {
    console.error(`❌ Erreur chargement reservation`, e);
    return [];
  }
}
