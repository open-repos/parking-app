<template>
  <div>
    <div class="flex items-center justify-between gap-4 mb-4">
      <div class="flex items-center gap-2">
        <label for="page-size" class="text-sm">Places par page :</label>
        <select
          id="page-size"
          v-model.number="spotPageSize"
          @change="onPageSizeChange"
          class="border rounded px-2 py-1 text-sm"
        >
          <option :value="4">4</option>
          <option :value="8">8</option>
          <option :value="12">12</option>
        </select>
      </div>

      <div class="flex items-center gap-2">
        <label for="lot-page-size" class="text-sm">Parkings par page :</label>
        <select
          id="lot-page-size"
          v-model.number="lotPageSize"
          @change="fetchParkingLots(`/parkinglots/?page_size=${lotPageSize}`)"
          class="border rounded px-2 py-1 text-sm"
        >
          <option :value="1">1</option>
          <option :value="2">2</option>
          <option :value="5">5</option>
        </select>
      </div>
    </div>

    <div
      v-for="lot in parkingLots"
      :key="lot.id"
      class="bg-white shadow rounded p-6 mb-6"
    >
      <div class="flex justify-between items-center mb-4">
        <div>
          <h2 class="text-lg font-semibold">{{ lot.name }}</h2>
        </div>
        <label class="inline-flex items-center cursor-pointer">
          <input
            type="checkbox"
            class="sr-only peer"
            @click="toggleLotFilter(lot)"
          />
          <div
            class="relative w-11 h-6 bg-gray-200 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-0.5 after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-green-600"
          ></div>
          <span class="ms-3 text-sm font-medium text-gray-600"
            >Disponibles uniquement</span
          >
        </label>
      </div>

      <ul class="grid grid-cols-2 md:grid-cols-4 gap-3">
        <li
          v-if="lot.spots.length > 0"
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
        <li v-else class="text-sm text-gray-500 col-span-full">
          Aucune place à afficher.
        </li>
      </ul>

      <div class="flex justify-center gap-2 mt-4">
        <button
          @click="loadPreviousSpots(lot)"
          :disabled="!lot.spotsPagination?.previous"
          class="px-3 py-1 bg-gray-200 rounded disabled:opacity-50"
        >
          Précédent
        </button>
        <button
          @click="loadNextSpots(lot)"
          :disabled="!lot.spotsPagination?.next"
          class="px-3 py-1 bg-gray-200 rounded disabled:opacity-50"
        >
          Suivant
        </button>
      </div>
    </div>

    <div class="flex justify-center gap-2">
      <button
        @click="fetchParkingLots(parkingLotsPagination.previous!)"
        :disabled="!parkingLotsPagination.previous"
        class="px-4 py-2 bg-gray-300 rounded disabled:opacity-50"
      >
        Précédent
      </button>
      <button
        @click="fetchParkingLots(parkingLotsPagination.next!)"
        :disabled="!parkingLotsPagination.next"
        class="px-4 py-2 bg-gray-300 rounded disabled:opacity-50"
      >
        Suivant
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { ref, onMounted, watch } from 'vue';
  import { apiFetch } from '@/services/api';
  import type {
    ParkingLot,
    ParkingSpot,
    PaginatedResponse,
  } from '@/types/models';

  const props = defineProps<{ lotPageSize: number; spotPageSize: number }>();

  const lotPageSize = ref(props.lotPageSize);
  const spotPageSize = ref(props.spotPageSize);

  const parkingLots = ref<
    (ParkingLot & {
      filterAvailableOnly: boolean;
      spots: ParkingSpot[];
      spotsPagination?: { next: string | null; previous: string | null };
    })[]
  >([]);

  const parkingLotsPagination = ref<{
    next: string | null;
    previous: string | null;
  }>({
    next: null,
    previous: null,
  });

  function buildSpotsUrl(
    lotId: number,
    pageSize: number,
    availableOnly: boolean
  ) {
    const params = new URLSearchParams({
      parking_lot: lotId.toString(),
      page_size: pageSize.toString(),
    });
    if (availableOnly) params.append('available', 'true');
    return `/parkingspots/?${params.toString()}`;
  }

  async function loadSpotsForLot(
    lot: (typeof parkingLots.value)[number],
    url: string
  ) {
    const response = await apiFetch<PaginatedResponse<ParkingSpot>>(url);
    lot.spots = response.results;
    lot.spotsPagination = { next: response.next, previous: response.previous };
  }

  async function toggleLotFilter(lot: (typeof parkingLots.value)[number]) {
    lot.filterAvailableOnly = !lot.filterAvailableOnly;
    const url = buildSpotsUrl(
      lot.id,
      spotPageSize.value,
      lot.filterAvailableOnly
    );
    await loadSpotsForLot(lot, url);
  }

  async function loadNextSpots(lot: (typeof parkingLots.value)[number]) {
    if (lot.spotsPagination?.next) {
      await loadSpotsForLot(lot, lot.spotsPagination.next);
    }
  }

  async function loadPreviousSpots(lot: (typeof parkingLots.value)[number]) {
    if (lot.spotsPagination?.previous) {
      await loadSpotsForLot(lot, lot.spotsPagination.previous);
    }
  }

  function onPageSizeChange() {
    for (const lot of parkingLots.value) {
      const url = buildSpotsUrl(
        lot.id,
        spotPageSize.value,
        lot.filterAvailableOnly
      );
      loadSpotsForLot(lot, url);
    }
  }

  async function fetchParkingLots(
    url: string = `/parkinglots/?page_size=${lotPageSize.value}`
  ) {
    try {
      const response = await apiFetch<PaginatedResponse<ParkingLot>>(url);
      parkingLots.value = response.results.map(lot => ({
        ...lot,
        filterAvailableOnly: false,
        spots: [],
        spotsPagination: { next: null, previous: null },
      }));

      parkingLotsPagination.value.next = response.next;
      parkingLotsPagination.value.previous = response.previous;

      for (const lot of parkingLots.value) {
        const url = buildSpotsUrl(
          lot.id,
          spotPageSize.value,
          lot.filterAvailableOnly
        );
        await loadSpotsForLot(lot, url);
      }
    } catch (e) {
      console.error('Erreur chargement paginé des parkings', e);
    }
  }

  watch(
    () => props.spotPageSize,
    () => {
      spotPageSize.value = props.spotPageSize;
      onPageSizeChange();
    }
  );

  watch(
    () => props.lotPageSize,
    () => {
      lotPageSize.value = props.lotPageSize;
      fetchParkingLots();
    }
  );

  onMounted(fetchParkingLots);
</script>
