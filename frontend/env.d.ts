/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** 後端 API 的 base URL；未設定時，本機開發會使用 Vite 的 `/api` 代理。 */
  readonly VITE_API_BASE_URL?: string
}

interface ImportMeta {
  readonly env: ImportMetaEnv
}
