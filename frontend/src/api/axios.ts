import axios from 'axios'

/**
 * 前端與後端共用的 Axios 連線通道。
 *
 * 本機開發預設使用 `/api`，由 Vite 代理至 FastAPI；
 * 部署時可透過 `VITE_API_BASE_URL` 指定後端網址。
 */
export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
})
