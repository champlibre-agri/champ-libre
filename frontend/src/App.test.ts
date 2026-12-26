// SPDX-License-Identifier: AGPL-3.0-or-later
import { afterEach, beforeEach, expect, test, vi } from 'vitest'
import { createApp, type App as VueApp } from 'vue'

import App from './App.vue'
import { i18n } from './i18n'

type Reply = { status?: number; body: unknown } | 'no-network'

const HEALTHY = { body: { server: true, database: true, maps: true } }
const VISITOR = { body: { name: null, csrf_token: 'token' } }
const CAMILLE = { body: { name: 'Camille', csrf_token: 'token' } }

let app: VueApp
let replies: Record<string, Reply>

beforeEach(() => {
  document.body.innerHTML = '<div id="app"></div>'
  vi.stubGlobal('fetch', async (url: string, init: RequestInit = {}) => {
    const reply = replies[`${init.method ?? 'GET'} ${url}`]
    if (!reply) throw new Error(`Unexpected call: ${init.method} ${url}`)
    if (reply === 'no-network') throw new TypeError('Failed to fetch')
    return new Response(JSON.stringify(reply.body), { status: reply.status ?? 200 })
  })
})

afterEach(() => {
  app.unmount()
  vi.unstubAllGlobals()
})

function open() {
  app = createApp(App).use(i18n)
  app.mount('#app')
}

const shown = (text: string) => vi.waitFor(() => expect(document.body.textContent).toContain(text))

function fillAndSubmit() {
  for (const input of document.querySelectorAll<HTMLInputElement>('form input[required]')) {
    input.value = 'camille'
    input.dispatchEvent(new Event('input'))
  }
  document.querySelector('form')!.dispatchEvent(new Event('submit', { cancelable: true }))
}

test('greets a visitor and offers to log in', async () => {
  replies = { 'GET /api/health': HEALTHY, 'GET /api/session': VISITOR }
  open()
  await shown('Me connecter')
  expect(document.querySelector('h1')!.textContent).toContain('Bonjour')
  expect(document.querySelector('[role=status]')!.textContent).toContain('Connecté')
})

test('greets by name after login', async () => {
  replies = {
    'GET /api/health': HEALTHY,
    'GET /api/session': VISITOR,
    'POST /api/session': CAMILLE,
  }
  open()
  await shown('Me connecter')
  fillAndSubmit()
  await shown('Bonjour Camille')
  expect(document.querySelector('form')).toBeNull()
})

test.each([
  [401, 'Identifiant ou mot de passe incorrect.'],
  [429, "Trop d'essais."],
])('explains a refused login (%i)', async (status, message) => {
  replies = {
    'GET /api/health': HEALTHY,
    'GET /api/session': VISITOR,
    'POST /api/session': { status, body: {} },
  }
  open()
  await shown('Me connecter')
  fillAndSubmit()
  await shown(message)
})

test('still opens without network', async () => {
  replies = { 'GET /api/health': 'no-network' }
  open()
  await shown('Pas de réseau')
  expect(document.body.textContent).toContain('Bonjour')
})

test('tells apart a broken server from a missing network', async () => {
  replies = {
    'GET /api/health': { status: 503, body: { server: true, database: false, maps: false } },
  }
  open()
  await shown('Serveur en panne')
})
