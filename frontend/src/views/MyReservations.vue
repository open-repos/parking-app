<template>
  <div>
    <div
      v-for="res in myReservations"
      :key="res.id"
      class="bg-white shadow rounded p-6 mb-6"
    >
      <div class="flex justify-between items-center mb-4">
        <div>
          <h2 class="text-lg font-semibold">
            {{ res.parking_spot_detail?.parking_lot.name }}
          </h2>
          <h3 class="text-md font-semibold">
            Place Parking {{ res.parking_spot_detail?.number }}
          </h3>
          <p class="text-sm text-gray-500">Date {{ res.date }}</p>
        </div>
        <button
          @click="deleteReservation(res.id)"
          class="text-red-600 hover:text-red-800 text-sm"
        >
          Supprimer
        </button>
      </div>
    </div>

    <div class="flex justify-center gap-2">
      <button
        @click="loadPreviousReservations"
        :disabled="!reservationsPagination.previous"
        class="px-4 py-2 bg-gray-300 rounded disabled:opacity-50"
      >
        Précédent
      </button>
      <button
        @click="loadNextReservations"
        :disabled="!reservationsPagination.next"
        class="px-4 py-2 bg-gray-300 rounded disabled:opacity-50"
      >
        Suivant
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { ref, onMounted } from 'vue';
  import { apiFetch } from '@/services/api';
  import { AuthService } from '@/services/authService';
  import type { Reservation, PaginatedResponse } from '@/types/models';

  const myReservations = ref<Reservation[]>([]);
  const reservationsPagination = ref<{
    next: string | null;
    previous: string | null;
  }>({
    next: null,
    previous: null,
  });

  async function loadReservations(url: string) {
    const response = await apiFetch<PaginatedResponse<Reservation>>(url);
    myReservations.value = response.results;
    reservationsPagination.value.next = response.next;
    reservationsPagination.value.previous = response.previous;
  }

  async function loadNextReservations() {
    if (reservationsPagination.value.next) {
      await loadReservations(reservationsPagination.value.next);
    }
  }

  async function loadPreviousReservations() {
    if (reservationsPagination.value.previous) {
      await loadReservations(reservationsPagination.value.previous);
    }
  }

  async function deleteReservation(id: number) {
    if (!confirm('Confirmer la suppression de cette réservation ?')) return;

    try {
      await apiFetch(`/reservations/${id}/`, { method: 'DELETE' });
      // recharge la page 1
      const user = AuthService.getUser();
      await loadReservations(`/reservations/?user=${user.pk}&expand=spot,lot`);
    } catch (error) {
      console.error('Erreur lors de la suppression de la réservation', error);
    }
  }
  onMounted(async () => {
    const user = AuthService.getUser();
    if (!user) throw new Error('Utilisateur non connecté');
    await loadReservations(`/reservations/?user=${user.pk}&expand=spot,lot`);
  });
</script>
