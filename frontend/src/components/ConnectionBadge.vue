<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
<script lang="ts">
export type Connection = 'checking' | 'online' | 'offline' | 'trouble'
</script>

<script setup lang="ts">
import { useI18n } from 'vue-i18n'

defineProps<{ connection: Connection }>()
const { t } = useI18n()
</script>

<template>
  <p class="badge" :class="{ good: connection === 'online' }" role="status">
    <svg
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      stroke-width="2.2"
      stroke-linecap="round"
      stroke-linejoin="round"
      aria-hidden="true"
    >
      <path d="M7 18a4 4 0 0 1-.5-8A6 6 0 0 1 18 9a4.5 4.5 0 0 1-1 9z" />
      <path :d="connection === 'online' ? 'M9.5 13.5l2 2 3.5-4' : 'M3 3l18 18'" />
    </svg>
    <strong>{{ t(`connection.${connection}`) }}</strong>
  </p>
</template>

<style scoped>
.badge {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  flex-shrink: 0;
  padding: 0.5rem 0.75rem;
  border-radius: 999px;
  background: var(--wait-bg);
  color: var(--wait-ink);
  font-size: 1rem;
}

.good {
  background: var(--good-bg);
  color: var(--good-ink);
}

svg {
  width: 1.375rem;
  height: 1.375rem;
}
</style>
