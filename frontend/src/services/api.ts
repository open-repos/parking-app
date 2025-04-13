import { API_BASE_URL } from '../config';
import { AuthService } from './authService';
import type {
  ParkingSpot,
  Reservation,
  PaginatedResponse,
} from '@/types/models';

// Modèle clair des erreurs de validation venant du backend Django
export type ErrorDetails = Record<string, string[]>;

export class ApiError extends Error {
  status: number;
  details?: ErrorDetails;

  constructor(message: string, status: number, details?: ErrorDetails) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
    this.details = details;
  }
}

// Fonction générique pour tous les appels API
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
  const isFullUrl =
    endpoint.startsWith('http://') || endpoint.startsWith('https://');
  const url = isFullUrl ? endpoint : `${API_BASE_URL}${endpoint}`;
  try {
    res = await fetch(url, {
      ...options,
      headers,
    });

    const contentType = res.headers.get('Content-Type') || '';

    if (!res.ok) {
      let message = `HTTP ${res.status}`;
      let details: ErrorDetails | undefined = undefined;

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

      throw new ApiError(message, res.status, details);
    }

    if (contentType.includes('application/json')) {
      return (await res.json()) as T;
    } else {
      return (await res.text()) as unknown as T;
    }
  } catch (error) {
    console.error('❌ Erreur dans apiFetch:', error);

    if (error instanceof ApiError) {
      throw error;
    }

    if (res === null) {
      throw new ApiError('Erreur réseau ou serveur injoignable', 0, {
        error_server: ['Impossible de contacter le serveur.'],
      });
    }

    throw new ApiError('Erreur inattendue.', res.status || 0, {
      error_server: ['Une erreur inconnue est survenue.'],
    });
  }
}

// Charger les spots pour un lot de parking
export async function fetchSpotsForLot(
  queryParams: Record<string, string> = {}
): Promise<ParkingSpot[]> {
  try {
    const query = new URLSearchParams(queryParams).toString();
    const url = `/parkingspots/?${query}`;
    return await apiFetch<ParkingSpot[]>(url);
  } catch (e) {
    console.error('❌ Erreur chargement places', e);
    return [];
  }
}

// Charger les réservations
export async function fetchReservations(
  queryParams: Record<string, string> = {}
): Promise<Reservation[]> {
  try {
    const query = new URLSearchParams(queryParams).toString();
    const url = `/reservations/?${query}`;
    return await apiFetch<Reservation[]>(url);
  } catch (e) {
    console.error('❌ Erreur chargement reservation', e);
    return [];
  }
}
