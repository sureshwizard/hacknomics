// vite.config.js — Monexa 2.0 (Frontend port 4081, Backend port 4080)
import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

export default ({ mode }) => {
  // Load environment variables (.env, .env.local, etc.)
  const env = loadEnv(mode, process.cwd(), '')

  // Backend base URL for API + audio proxy (default: http://127.0.0.1:4080)
  const apiBase = (env.VITE_API_BASE || 'http://127.0.0.1:4080').replace(/\/$/, '')

  console.log('\x1b[36m%s\x1b[0m', `✅ Proxying /api and /audio -> ${apiBase}`)
  console.log('\x1b[33m%s\x1b[0m', `🚀 Frontend running on http://127.0.0.1:4081`)

  return defineConfig({
    plugins: [react()],

    server: {
      host: '127.0.0.1',
      port: 4081,       // ✅ Frontend now runs here
      strictPort: true, // ensures port conflict error instead of fallback
      proxy: {
        // Proxy all /api requests to backend
        '^/api/.*': {
          target: apiBase,
          changeOrigin: true,
          secure: false,
          rewrite: (path) => path.replace(/^\/api/, '/api'),
        },

        // Proxy /audio requests (TTS MP3 playback)
        '^/audio/.*': {
          target: apiBase,
          changeOrigin: true,
          secure: false,
          rewrite: (path) => path.replace(/^\/audio/, '/audio'),
        },
      },
    },

    resolve: {
      alias: {
        '@': path.resolve(__dirname, 'src'),
      },
    },

    optimizeDeps: {
      include: ['react', 'react-dom'],
    },
  })
}
