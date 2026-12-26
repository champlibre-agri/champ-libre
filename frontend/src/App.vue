<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
<script setup lang="ts">
import { onMounted, onUnmounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'

import { ApiError, fetchHealth, fetchSession, logOut, type Health, type Session } from './api'
import ConnectionBadge, { type Connection } from './components/ConnectionBadge.vue'
import LoginForm from './components/LoginForm.vue'
import StatusList from './components/StatusList.vue'

const { t } = useI18n()

const connection = ref<Connection>('checking')
const health = ref<Health | null>(null)
const session = ref<Session | null>(null)
const offlineReady = ref(false)
const busy = ref(false)
const error = ref('')

async function refresh() {
  if (busy.value) return
  busy.value = true
  try {
    health.value = await fetchHealth()
    const healthy = Object.values(health.value).every(Boolean)
    if (healthy) session.value = await fetchSession()
    connection.value = healthy ? 'online' : 'trouble'
  } catch (cause) {
    health.value = null
    connection.value = cause instanceof ApiError && cause.kind === 'network' ? 'offline' : 'trouble'
  } finally {
    busy.value = false
  }
}

async function leave() {
  error.value = ''
  try {
    session.value = await logOut()
  } catch (cause) {
    error.value = t(`errors.${cause instanceof ApiError ? cause.kind : 'unexpected'}`)
  }
}

function refreshWhenVisible() {
  if (document.visibilityState === 'visible') void refresh()
}

onMounted(() => {
  void refresh()
  // Resolves once the offline copy of the app is stored on the device.
  void navigator.serviceWorker?.ready.then(() => (offlineReady.value = true))
  window.addEventListener('online', refresh)
  window.addEventListener('offline', refresh)
  document.addEventListener('visibilitychange', refreshWhenVisible)
})

onUnmounted(() => {
  window.removeEventListener('online', refresh)
  window.removeEventListener('offline', refresh)
  document.removeEventListener('visibilitychange', refreshWhenVisible)
})
</script>

<template>
  <main>
    <header>
      <div>
        <p class="app-name">{{ t('app.name') }}</p>
        <h1>
          {{ session?.name ? t('hello.named', { name: session.name }) : t('hello.anonymous') }}
        </h1>
      </div>
      <ConnectionBadge :connection="connection" />
    </header>

    <StatusList :health="health" :offline-ready="offlineReady" />
    <button type="button" :disabled="busy" @click="refresh">{{ t('checks.retry') }}</button>

    <LoginForm v-if="session && !session.name" @logged-in="session = $event" />
    <button v-else-if="session" type="button" @click="leave">{{ t('login.logout') }}</button>
    <p v-if="error" role="alert">{{ error }}</p>
  </main>
</template>

<style scoped>
header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
}

.app-name {
  color: var(--ink-soft);
  font-size: 1rem;
}
</style>
