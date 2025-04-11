<template>
  <div>
    <h1>Liste des parkings</h1>
    <ul>
      <li v-for="lot in parkingLots" :key="lot.id">
        {{ lot.name }} - {{ lot.location }}
      </li>
    </ul>
  </div>
</template>

<script setup>
  import { ref, onMounted } from 'vue';
  const parkingLots = ref([]);

  onMounted(async () => {
    const res = await fetch('/api/parkinglots/');
    parkingLots.value = await res.json();
  });
</script>
