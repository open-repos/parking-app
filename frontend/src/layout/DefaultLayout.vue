<template>
  <div class="min-h-screen bg-gray-100">
    <Navbar />
    <main class="max-w-5xl mx-auto p-4">
      <router-view />
    </main>
  </div>
</template>

<script setup>
  import Navbar from '@/components/Navbar.vue';
</script>
