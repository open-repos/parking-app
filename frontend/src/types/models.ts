// Utilisateur personnalisé
export interface User {
  id: number;
  first_name: string;
  last_name: string;
  email: string;
  is_active: boolean;
  is_staff: boolean;
  username: string;
  pk: string;
}

// Point géographique (GeoJSON)
export interface GeoJSONPoint {
  type: 'Point';
  coordinates: [number, number]; // [longitude, latitude]
}

// Polygone géographique (GeoJSON)
export interface GeoJSONPolygon {
  type: 'Polygon';
  coordinates: number[][][];
}

// Ville
export interface City {
  id: number;
  name: string;
  postal_code: string;
  country: string;
  geom: GeoJSONPolygon;
}

// ParkingLot (parking)
export interface ParkingLot {
  id: number;
  name: string;
  position?: GeoJSONPoint | null;
  city?: City | null;
  spots?: ParkingSpot[]; // Optionnel, dépend de l'API (expand)
}

// ParkingSpot (place de parking)
export interface ParkingSpot {
  id: number;
  number: number;
  available: boolean;
  price: number;
  parking_lot: number; // id ou objet complet selon ton API
}

// Réservation
export interface Reservation {
  id: number;
  date: string; // ISO format
  user: number; // id de l'utilisateur, ou objet complet selon l'API
  parking_spot: number; // id du spot, ou objet complet selon l'API
  parking_spot_detail?: ParkingSpotDetail; // Optionnel si expand
}

// Détails complets du spot réservé (avec parking lot)
export interface ParkingSpotDetail extends Omit<ParkingSpot, 'parking_lot'> {
  parking_lot: ParkingLot;
}

export interface ParkingLotWithSpots extends ParkingLot {
  filterAvailableOnly: boolean;
  spots: ParkingSpot[];
}

// Réponse paginée générique
export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

// Réponse de login contenant une clé (token)
export interface AuthLoginResponse {
  key: string;
}

// Réponse de l'endpoint auth/user de Django
export interface AuthUser {
  id: number;
  first_name: string;
  last_name: string;
  email: string;
  username: string;
  is_active: boolean;
  is_staff: boolean;
  pk: string;
}
