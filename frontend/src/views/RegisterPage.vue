<template>
  <div class="auth-form">
    <h2>Inscription</h2>
    <form class="space-y-4 max-w-md mx-auto" @submit.prevent="register">
      <div>
        <label class="form-label" for="email">Email</label>
        <input
          type="email"
          v-model="email"
          id="email"
          class="form-input"
          placeholder="Email"
          required
        />
        <p v-if="errors.email" class="text-red-500 text-sm mt-1">
          {{ errors.email[0] }}
        </p>
      </div>
      <div>
        <label class="form-label" for="username">Username</label>
        <input
          type="text"
          v-model="username"
          id="username"
          class="form-input"
          placeholder="Username"
          required
        />
        <p v-if="errors.username" class="text-red-500 text-sm mt-1">
          {{ errors.username[0] }}
        </p>
      </div>
      <div>
        <label class="form-label" for="password">Mot de passe</label>
        <input
          type="password"
          v-model="password1"
          id="password1"
          class="form-input"
          placeholder="Mot de passe"
          required
        />
        <p v-if="errors.password1" class="text-red-500 text-sm mt-1">
          {{ errors.password1[0] }}
        </p>
      </div>
      <div>
        <label class="form-label" for="password"
          >Confirmation de mot de passe</label
        >
        <input
          type="password"
          v-model="password2"
          id="password2"
          class="form-input"
          placeholder="Mot de passe"
          required
        />
        <p v-if="errors.password2" class="text-red-500 text-sm mt-1">
          {{ errors.password2[0] }}
        </p>
      </div>
      <p
        v-if="errors.non_field_errors"
        class="text-red-600 bg-red-100 p-2 rounded"
      >
        {{ errors.non_field_errors[0] }}
      </p>
      <p v-if="errors.error_server" class="text-red-600 bg-red-100 p-2 rounded">
        {{ errors.error_server[0] }}
      </p>
      <button type="submit" class="form-button">S'inscrire</button>
    </form>
  </div>
</template>

<script setup lang="ts">
  import { ref } from 'vue';
  import { apiFetch, ApiError } from '@/services/api';
  import { useRouter } from 'vue-router';

  const router = useRouter();
  const email = ref('');
  const password1 = ref('');
  const password2 = ref('');
  const errors = ref<Record<string, string[]>>({});
  const username = ref('');

  async function register() {
    try {
      const res = await apiFetch(
        '/auth/registration/',
        {
          method: 'POST',
          body: JSON.stringify({
            email: email.value,
            password1: password1.value,
            password2: password2.value,
            username: username.value,
          }),
        },
        false
      );

      console.log('Succès !', res);
      await router.push('/dashboard');
    } catch (err: unknown) {
      if (err instanceof ApiError && err.status === 400 && err.details) {
        console.log(err);
        errors.value = err.details;
      } else {
        errors.value = { non_field_errors: ['Erreur inconnue'] };
        console.error('Erreur inconnue', err);
      }
    }
  }
</script>

<style scoped>
  .auth-form {
    max-width: 400px;
    margin: auto;
  }
</style>
