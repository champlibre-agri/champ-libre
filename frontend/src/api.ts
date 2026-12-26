// SPDX-License-Identifier: AGPL-3.0-or-later
export interface Health {
  server: boolean
  database: boolean
  maps: boolean
}

export interface Session {
  name: string | null
  csrf_token: string
}

export type ErrorKind = 'invalid_credentials' | 'locked' | 'network' | 'unexpected'

export class ApiError extends Error {
  constructor(readonly kind: ErrorKind) {
    super(kind)
  }
}

const TIMEOUT_MS = 10_000

async function call(path: string, init: RequestInit = {}): Promise<Response> {
  try {
    return await fetch(`/api${path}`, {
      ...init,
      cache: 'no-store',
      signal: AbortSignal.timeout(TIMEOUT_MS),
    })
  } catch {
    throw new ApiError('network')
  }
}

async function readJson<T>(response: Response): Promise<T> {
  try {
    return (await response.json()) as T
  } catch {
    throw new ApiError('unexpected')
  }
}

function kindOf(status: number): ErrorKind {
  if (status === 401) return 'invalid_credentials'
  if (status === 429) return 'locked'
  return 'unexpected'
}

async function sessionCall(init?: RequestInit): Promise<Session> {
  const response = await call('/session', init)
  if (!response.ok) throw new ApiError(kindOf(response.status))
  return readJson<Session>(response)
}

export async function fetchHealth(): Promise<Health> {
  const response = await call('/health')
  // 503 still carries the details of what is broken.
  if (!response.ok && response.status !== 503) throw new ApiError('unexpected')
  return readJson<Health>(response)
}

export const fetchSession = () => sessionCall()

export async function logIn(username: string, password: string): Promise<Session> {
  // Always ask for a fresh token: it changes at each login and logout.
  const { csrf_token } = await fetchSession()
  return sessionCall({
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrf_token },
    body: JSON.stringify({ username, password }),
  })
}

export async function logOut(): Promise<Session> {
  const { csrf_token } = await fetchSession()
  return sessionCall({ method: 'DELETE', headers: { 'X-CSRFToken': csrf_token } })
}
