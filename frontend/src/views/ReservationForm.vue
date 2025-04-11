<template>
  <form
    @submit.prevent="submitReservation"
    class="space-y-4 max-w-md mx-auto bg-white p-6 rounded shadow"
  >
    <h2 class="text-xl font-bold mb-4">Réserver une place</h2>

    <label for="parkingLot">Parking :</label>
    <select v-model="selectedLotId" required class="form-input w-full">
      <option disabled value="">-- Choisir un parking --</option>
      <option v-for="lot in lots" :key="lot.id" :value="lot.id">
        {{ lot.name }} - {{ lot.location }}
      </option>
    </select>

    <label for="parkingSpot">Place :</label>
    <select
      v-model="selectedSpotId"
      required
      class="form-input w-full"
      :disabled="availableSpots.length === 0"
    >
      <option disabled value="">-- Choisir une place --</option>
      <option v-for="spot in availableSpots" :key="spot.id" :value="spot.id">
        Place {{ spot.number }}
      </option>
    </select>
    <ul
      v-if="Object.keys(errors).length"
      class="bg-red-100 text-red-700 p-3 rounded space-y-1"
    >
      <li v-for="(messages, field) in errors" :key="field">
        <strong>{{ field }}:</strong> {{ messages[0] }}
      </li>
    </ul>

    <button
      type="submit"
      class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
    >
      Réserver
    </button>

    <p v-if="success" class="text-green-600 mt-2">
      Réservation effectuée avec succès ✅
    </p>
  </form>
</template>

<script setup lang="ts">
  import { ref, onMounted, watch } from 'vue';
  import { apiFetch, fetchSpotsForLot, ApiError } from '@/services/api';
  import { AuthService } from '@/services/authService';

  const lots = ref<any[]>([]);
  const availableSpots = ref<any[]>([]);
  const selectedLotId = ref('');
  const selectedSpotId = ref('');
  const success = ref(false);
  const errors = ref<Record<string, string[]>>({});

  onMounted(async () => {
    try {
      lots.value = await apiFetch('/api/parkinglots/');
    } catch (e) {
      errors.value = 'Erreur lors du chargement des parkings.';
    }
  });

  // 🔁 Recharger les spots à chaque changement de parking sélectionné
  watch(selectedLotId, async newLotId => {
    if (newLotId) {
      availableSpots.value = await fetchSpotsForLot({
        parking_lot: newLotId,
        available: 'true',
      });
    } else {
      availableSpots.value = [];
    }
  });

  async function submitReservation() {
    const user = AuthService.getUser();
    console.log('user', user);
    try {
      await apiFetch('/api/reservations/', {
        method: 'POST',
        body: JSON.stringify({
          parking_spot: selectedSpotId.value,
          user: user.pk,
        }),
      });
      success.value = true;
      errors.value = '';
    } catch (err: any) {
      if (err instanceof ApiError && err.details) {
        errors.value = err.details;
      } else {
        error.value = err.message || 'Erreur inconnue';
      }
    }
  }
</script>
