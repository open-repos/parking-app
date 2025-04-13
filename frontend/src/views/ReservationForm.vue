<template>
  <form
    @submit.prevent="submitReservation"
    class="space-y-4 max-w-md mx-auto bg-white p-6 rounded shadow"
  >
    <h2 class="text-xl font-bold mb-4">Réserver une place</h2>

    <label for="parkingLot">Parking :</label>
    <Combobox v-model="selectedLotId">
      <div class="relative" ref="lotComboboxRef">
        <ComboboxInput
          class="form-input w-full"
          :displayValue="id => lots.find(l => l.id === id)?.name || ''"
          @focus="onLotFocus"
        />
        <ComboboxOptions
          static
          v-show="lotComboboxOpen"
          class="absolute z-10 mt-1 max-h-60 w-full bg-white shadow overflow-auto rounded"
        >
          <ComboboxOption
            v-for="lot in lots"
            :key="lot.id"
            :value="lot.id"
            class="px-4 py-2 cursor-pointer hover:bg-indigo-100"
            @click="lotComboboxOpen = false"
          >
            {{ lot.name }}
          </ComboboxOption>
          <div
            v-if="lotsPagination.next"
            class="px-4 py-2 text-sm text-blue-600 cursor-pointer"
            @click="loadLots(lotsPagination.next)"
          >
            Charger plus de parkings...
          </div>
        </ComboboxOptions>
      </div>
    </Combobox>

    <label for="parkingSpot">Place :</label>
    <Combobox v-model="selectedSpotId" :disabled="availableSpots.length === 0">
      <div class="relative" ref="spotComboboxRef">
        <ComboboxInput
          class="form-input w-full"
          :displayValue="
            id => availableSpots.find(s => s.id === id)?.number || ''
          "
          @focus="onSpotFocus"
        />
        <ComboboxOptions
          static
          v-show="spotComboboxOpen"
          class="absolute z-10 mt-1 max-h-60 w-full bg-white shadow overflow-auto rounded"
        >
          <ComboboxOption
            v-for="spot in availableSpots"
            :key="spot.id"
            :value="spot.id"
            class="px-4 py-2 cursor-pointer hover:bg-indigo-100"
            @click="spotComboboxOpen = false"
          >
            Place {{ spot.number }}
          </ComboboxOption>
          <div
            v-if="spotsPagination.next"
            class="px-4 py-2 text-sm text-blue-600 cursor-pointer"
            @click="loadSpots(spotsPagination.next)"
          >
            Charger plus de places...
          </div>
        </ComboboxOptions>
      </div>
    </Combobox>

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
  import { ref, onMounted, watch, onBeforeUnmount } from 'vue';
  import {
    Combobox,
    ComboboxInput,
    ComboboxOptions,
    ComboboxOption,
  } from '@headlessui/vue';
  import { apiFetch, ApiError } from '@/services/api';
  import { AuthService } from '@/services/authService';
  import { PaginatedResponse, ParkingLot, ParkingSpot } from '@/types/models';

  const lots = ref<any[]>([]);
  const lotsPagination = ref<{ next: string | null }>({ next: null });
  const availableSpots = ref<any[]>([]);
  const spotsPagination = ref<{ next: string | null }>({ next: null });

  const selectedLotId = ref('');
  const selectedSpotId = ref('');
  const success = ref(false);
  const errors = ref<Record<string, string[]>>({});

  const lotComboboxOpen = ref(false);
  const spotComboboxOpen = ref(false);

  const lotComboboxRef = ref<HTMLElement | null>(null);
  const spotComboboxRef = ref<HTMLElement | null>(null);

  function onLotFocus() {
    lotComboboxOpen.value = true;
    if (lots.value.length === 0) {
      loadLots();
    }
  }

  function onSpotFocus() {
    spotComboboxOpen.value = true;
  }

  function handleClickOutside(event: MouseEvent) {
    if (
      lotComboboxRef.value &&
      !lotComboboxRef.value.contains(event.target as Node)
    ) {
      lotComboboxOpen.value = false;
    }
    if (
      spotComboboxRef.value &&
      !spotComboboxRef.value.contains(event.target as Node)
    ) {
      spotComboboxOpen.value = false;
    }
  }

  document.addEventListener('click', handleClickOutside);
  onBeforeUnmount(() => {
    document.removeEventListener('click', handleClickOutside);
  });

  async function loadLots(url: string = '/parkinglots/?page_size=10') {
    try {
      const response = await apiFetch<PaginatedResponse<ParkingLot>>(url);
      lots.value.push(...response.results);
      lotsPagination.value.next = response.next;
    } catch (e) {
      errors.value = { global: ['Erreur lors du chargement des parkings.'] };
    }
  }

  async function loadSpots(url: string) {
    try {
      const response = await apiFetch<PaginatedResponse<ParkingSpot>>(url);
      availableSpots.value.push(...response.results);
      spotsPagination.value.next = response.next;
    } catch (e) {
      errors.value = { global: ['Erreur lors du chargement des places.'] };
    }
  }

  watch(selectedLotId, async newLotId => {
    if (newLotId) {
      availableSpots.value = [];
      const initialUrl = `/parkingspots/?parking_lot=${newLotId}&available=true&page_size=10`;
      await loadSpots(initialUrl);
    } else {
      availableSpots.value = [];
      spotsPagination.value.next = null;
    }
  });

  async function submitReservation() {
    const user = AuthService.getUser();
    try {
      await apiFetch('/reservations/', {
        method: 'POST',
        body: JSON.stringify({
          parking_spot: selectedSpotId.value,
          user: user.pk,
        }),
      });
      success.value = true;
      errors.value = {};
      selectedSpotId.value = '';
      selectedLotId.value = '';
      availableSpots.value = [];
    } catch (err: any) {
      if (err instanceof ApiError && err.details) {
        errors.value = err.details;
      } else {
        errors.value = { global: [err.message || 'Erreur inconnue'] };
      }
    }
  }
</script>
