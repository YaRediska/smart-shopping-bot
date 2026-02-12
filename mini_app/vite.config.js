import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: true,
    // Разрешаем запросы с любых хостов (в т.ч. туннели: ngrok, serveo и т.д.) для Telegram Mini App
    allowedHosts: true,
  },
})