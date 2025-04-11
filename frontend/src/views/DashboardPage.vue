<template>
  <div class="space-y-6">
    <h1 class="text-2xl font-bold">Dashboard</h1>

    <!-- Onglets -->
    <div class="flex space-x-4 border-b mb-4">
      <button
        v-for="tab in tabs"
        :key="tab"
        @click="activeTab = tab"
        class="py-2 px-4 font-medium border-b-2 transition-colors duration-200"
        :class="
          activeTab === tab
            ? 'border-blue-600 text-blue-600'
            : 'border-transparent text-gray-500 hover:text-blue-600'
        "
      >
        {{ tab }}
      </button>
    </div>

    <!-- Tab : Parkings -->
    <div v-if="activeTab === 'Parkings'">
      <div
        v-for="lot in parkingLots"
        :key="lot.id"
        class="bg-white shadow rounded p-6 mb-6"
      >
        <div class="flex justify-between items-center mb-4">
          <div>
            <h2 class="text-lg font-semibold">{{ lot.name }}</h2>
            <p class="text-sm text-gray-500">{{ lot.location }}</p>
          </div>

          <!-- Toggle filtre -->
          <label class="inline-flex items-center me-5 cursor-pointer">
            <input
              type="checkbox"
              class="sr-only peer"
              @click="toggleLotFilter(lot)"
            />
            <div
              class="relative w-11 h-6 bg-gray-200 rounded-full peer dark:bg-gray-700 peer-focus:ring-4 peer-focus:ring-green-300 dark:peer-focus:ring-green-800 peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-0.5 after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-green-600 dark:peer-checked:bg-green-600"
            ></div>
            <span class="ms-3 text-sm font-medium text-gray-600"
              >Disponibles uniquement</span
            >
          </label>
        </div>

        <!-- Places -->
        <ul class="grid grid-cols-2 md:grid-cols-4 gap-3">
          <li
            v-for="spot in lot.spots"
            :key="spot.id"
            class="flex items-center space-x-2"
          >
            <span
              class="h-3 w-3 rounded-full"
              :class="spot.available ? 'bg-green-500' : 'bg-red-500'"
            ></span>
            <span class="text-sm">Place {{ spot.number }}</span>
          </li>
        </ul>
      </div>
    </div>

    <!-- Tab : Réservations -->
    <div v-if="activeTab === 'Mes réservations'">
      <div
        v-for="res in myReservations"
        :key="res.id"
        class="bg-white shadow rounded p-6 mb-6"
      >
        <div class="flex justify-between items-center mb-4">
          <div>
            <h2 class="text-lg font-semibold">
              {{ res.parking_spot_detail.parking_lot.name }} -
              {{ res.parking_spot_detail.parking_lot.location }}
            </h2>
            <h3 class="text-md font-semibold">
              Place Parking {{ res.parking_spot_detail.number }}
            </h3>
            <p class="text-sm text-gray-500">Date {{ res.date }}</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { ref, onMounted } from 'vue';
  import {
    apiFetch,
    fetchSpotsForLot,
    fetchReservations,
  } from '@/services/api';
  import { AuthService } from '@/services/authService';

  const tabs = ['Parkings', 'Mes réservations'];
  const activeTab = ref('Parkings');

  const parkingLots = ref<any[]>([]);
  const myReservations = ref<any[]>([]);

  async function toggleLotFilter(lot: any) {
    lot.filterAvailableOnly = !lot.filterAvailableOnly;
    lot.spots = await fetchSpotsForLot({
      parking_lot: lot.id,
      ...(lot.filterAvailableOnly ? { available: 'true' } : {}),
    });
  }

  onMounted(async () => {
    try {
      const user = AuthService.getUser();
      const reservations = await fetchReservations({
        user: user.pk,
        expand: 'spot,lot',
      });
      myReservations.value = reservations;

      const lots = await apiFetch('/api/parkinglots/');
      lots.forEach((lot: any) => {
        lot.filterAvailableOnly = false;
        lot.spots = [];
      });
      parkingLots.value = lots;

      for (const lot of parkingLots.value) {
        lot.spots = await fetchSpotsForLot({
          parking_lot: lot.id,
        });
      }
    } catch (e) {
      console.error('Erreur chargement des parkings', e);
    }
  });
</script>
