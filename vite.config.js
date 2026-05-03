import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: './static/dist', // Le résultat ira ici
    rollupOptions: {
      input: './static/src/main.jsx',
    },
  },
});