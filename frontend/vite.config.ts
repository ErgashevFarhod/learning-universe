import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
export default defineConfig({plugins:[react()],build:{rollupOptions:{output:{manualChunks(id){if(id.includes('/node_modules/@lezer/'))return 'editor-parsers';if(id.includes('/node_modules/@codemirror/'))return 'editor-engine'}}}},server:{proxy:{'/api':'http://127.0.0.1:8000','/admin':'http://127.0.0.1:8000','/static':'http://127.0.0.1:8000'}}});
