// SPDX-License-Identifier: AGPL-3.0-or-later
import '@fontsource/atkinson-hyperlegible/latin-400.css'
import '@fontsource/atkinson-hyperlegible/latin-700.css'
import '@fontsource/atkinson-hyperlegible/latin-ext-400.css'
import '@fontsource/atkinson-hyperlegible/latin-ext-700.css'
import './style.css'

import { registerSW } from 'virtual:pwa-register'
import { createApp } from 'vue'

import App from './App.vue'
import { i18n } from './i18n'

registerSW({ immediate: true })
createApp(App).use(i18n).mount('#app')
