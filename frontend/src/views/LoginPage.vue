<template>
  <form class="space-y-4 max-w-md mx-auto" @submit.prevent="login">
    <div>
      <label class="form-label" for="email">Email</label>
      <input type="email" v-model="email" id="email" class="form-input" />
    </div>
    <div>
      <label class="form-label" for="password">Mot de passe</label>
      <input
        type="password"
        v-model="password"
        id="password"
        class="form-input"
      />
    </div>
    <button type="submit" class="form-button">Connexion</button>
  </form>
</template>

<script setup lang="ts">
  import { apiFetch } from '@/services/api';
  import { ref } from 'vue';
  import { useRouter } from 'vue-router';
  import { AuthService } from '@/services/authService';

  const router = useRouter();
  const email = ref('');
  const password = ref('');

  async function login() {
    const success = await AuthService.login(email.value, password.value);
    if (!success) {
      alert('Erreur de connexion');
      return;
    } else {
      await router.push('/dashboard');
    }
  }
</script>

<style scoped>
  .auth-form {
    max-width: 400px;
    margin: auto;
  }
</style>
