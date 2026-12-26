<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
<script setup lang="ts">
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'

import { ApiError, logIn, type Session } from '../api'

const emit = defineEmits<{ loggedIn: [session: Session] }>()
const { t } = useI18n()

const username = ref('')
const password = ref('')
const visible = ref(false)
const busy = ref(false)
const error = ref('')

async function submit() {
  busy.value = true
  error.value = ''
  try {
    emit('loggedIn', await logIn(username.value, password.value))
  } catch (cause) {
    error.value = t(`errors.${cause instanceof ApiError ? cause.kind : 'unexpected'}`)
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <form @submit.prevent="submit">
    <h2>{{ t('login.title') }}</h2>
    <label>
      {{ t('login.username') }}
      <input
        v-model="username"
        type="text"
        name="username"
        autocomplete="username"
        autocapitalize="none"
        spellcheck="false"
        required
      />
    </label>
    <label>
      {{ t('login.password') }}
      <input
        v-model="password"
        :type="visible ? 'text' : 'password'"
        name="password"
        autocomplete="current-password"
        autocapitalize="none"
        spellcheck="false"
        required
      />
    </label>
    <label class="toggle">
      <input v-model="visible" type="checkbox" />
      {{ t('login.show_password') }}
    </label>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <button class="primary" type="submit" :disabled="busy">{{ t('login.submit') }}</button>
  </form>
</template>

<style scoped>
form {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

label {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.toggle {
  flex-direction: row;
  align-items: center;
  gap: 0.75rem;
  min-height: 3.5rem;
}

.toggle input {
  width: 1.75rem;
  height: 1.75rem;
  accent-color: var(--action);
}

.error {
  padding: 0.75rem 0.875rem;
  border-radius: 0.875rem;
  background: var(--wait-bg);
  color: var(--wait-ink);
  font-weight: 700;
}
</style>
