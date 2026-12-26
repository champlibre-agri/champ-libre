// SPDX-License-Identifier: AGPL-3.0-or-later
import { createI18n } from 'vue-i18n'
import fr from './locales/fr.json'

export const i18n = createI18n({ legacy: false, locale: 'fr', messages: { fr } })
