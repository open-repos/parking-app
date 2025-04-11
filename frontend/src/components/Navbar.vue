<template>
  <nav
    class="bg-white shadow px-6 py-4 flex items-center justify-between flex-wrap"
  >
    <div class="flex items-center space-x-3">
      <span class="text-2xl font-bold text-indigo-600">ParkingApp</span>
    </div>

    <button
      @click="isOpen = !isOpen"
      class="md:hidden text-gray-600 hover:text-indigo-600 focus:outline-none"
    >
      <svg
        class="w-6 h-6"
        fill="none"
        stroke="currentColor"
        viewBox="0 0 24 24"
      >
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          stroke-width="2"
          d="M4 6h16M4 12h16M4 18h16"
        />
      </svg>
    </button>

    <ul
      :class="[
        'text-gray-600 font-medium',
        'w-full md:w-auto md:flex md:items-center mt-4 md:mt-0 space-y-2 md:space-y-0 md:space-x-4',
        isOpen ? 'block' : 'hidden md:flex',
      ]"
    >
      <li v-for="route in publicRoutes" :key="route.path">
        <router-link :to="route.path" class="hover:text-indigo-600 block">
          {{ route.name }}
        </router-link>
      </li>
    </ul>
  </nav>
</template>

<script setup lang="ts">
  import { ref, computed } from 'vue';
  import { useRouter } from 'vue-router';

  const isOpen = ref(false);
  const router = useRouter();

  // Filtrer les routes visibles dans la navbar (par exemple sans props dynamiques)
  const publicRoutes = computed(() => {
    const layoutRoute = router.options.routes.find(r => r.path === '/');
    return (
      layoutRoute?.children?.filter(
        r => r.meta?.showInNav !== false && r.name
      ) || []
    );
  });
</script>
