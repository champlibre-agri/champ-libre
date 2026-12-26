<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'

import type { Health } from '../api'

const props = defineProps<{ health: Health | null; offlineReady: boolean }>()
const { t } = useI18n()

const checks = computed(() => [
  { id: 'server', ok: props.health?.server },
  { id: 'database', ok: props.health?.database },
  { id: 'maps', ok: props.health?.maps },
  { id: 'device', ok: props.offlineReady },
])

function answer(ok: boolean | undefined) {
  if (ok === undefined) return t('checks.unknown')
  return ok ? t('checks.ok') : t('checks.ko')
}
</script>

<template>
  <section>
    <h2>{{ t('checks.title') }}</h2>
    <dl>
      <div v-for="check in checks" :key="check.id">
        <dt>{{ t(`checks.${check.id}`) }}</dt>
        <dd :class="{ good: check.ok }">{{ answer(check.ok) }}</dd>
      </div>
    </dl>
  </section>
</template>

<style scoped>
dl {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin: 0.5rem 0 0;
}

dl div {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.75rem 0.875rem;
  border-radius: 0.875rem;
  background: var(--surface);
}

dd {
  margin: 0;
  padding: 0.125rem 0.75rem;
  border-radius: 999px;
  background: var(--wait-bg);
  color: var(--wait-ink);
  font-weight: 700;
}

dd.good {
  background: var(--good-bg);
  color: var(--good-ink);
}
</style>
