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

    <ParkingsListWithSlots
      v-if="activeTab === 'Parkings'"
      :lotPageSize="lotPageSize"
      :spotPageSize="spotPageSize"
    />

    <MyReservations v-if="activeTab === 'Mes réservations'" />
  </div>
</template>

<script setup lang="ts">
  import { ref } from 'vue';
  import ParkingsListWithSlots from './ParkingsListWithSlots.vue';
  import MyReservations from './MyReservations.vue';

  const tabs = ['Parkings', 'Mes réservations'];
  const activeTab = ref('Parkings');
  const lotPageSize = ref(2);
  const spotPageSize = ref(8);
</script>
