<template>
  <div
    class="min-h-screen flex flex-col items-center justify-center text-center p-8"
  >
    <h1 class="text-5xl font-extrabold text-indigo-600 mb-2">Oups !</h1>
    <p class="text-xl text-gray-700 mb-4">
      La page que vous cherchez est introuvable.
    </p>
    <router-link
      to="/dashboard"
      class="text-white bg-indigo-600 px-6 py-2 rounded hover:bg-indigo-700"
    >
      Retour au dashboard
    </router-link>
  </div>
</template>

<script setup>
  // pas besoin de logique ici pour une page statique
</script>
