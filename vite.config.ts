// import fs from 'fs';
// import path from 'path';
import { fileURLToPath, URL } from 'url';
import { defineConfig } from 'vite';
import vue from '@vitejs/plugin-vue';
import vuetify from 'vite-plugin-vuetify';
import { visualizer } from 'rollup-plugin-visualizer';
import compression from 'vite-plugin-compression';
// @ts-ignore
import config  from './src/serverconfig'
// https://vitejs.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    vuetify({
      autoImport: true
      //styles: "expose",
    }),
    // 打包分析工具
    visualizer({
      open: true,
      filename: 'stats.html'
    }),
    // Gzip 压缩
    compression({
      verbose: true,
      threshold: 10240,
      algorithm: 'gzip',
      ext: '.gz',
    })
  ],
  resolve: {
    alias: {
      //@ts-ignore
      '@': fileURLToPath(new URL('./src', import.meta.url))
    }
  },
  css: {
    preprocessorOptions: {
      scss: {}
    }
  },
  optimizeDeps: {
    exclude: ['vuetify'],
    entries: ['./src/**/*.vue']
  },
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules')) {
            if (id.includes('vue')) return 'vue';
            if (id.includes('lodash')) return 'lodash';
            return 'vendor';
          }
        }
      }
    },
    terserOptions: {
      compress: {
        drop_console: true,
        drop_debugger: true
      }
    },
    brotliSize: true,
    cssCodeSplit: true,
    sourcemap: false
  },
  server: {
    open: true,      // 自动打开默认浏览器
    // https 配置（仅在需要时启用）,将以下注释取消，同时防火墙需要暂时关闭，否则会报错，同时用firefox浏览器访问项目主页。
    // https: {
    //   cert: fs.readFileSync(path.join(__dirname,'./sslDevFiles/ca.crt')),
    //   key: fs.readFileSync(path.join(__dirname, './sslDevFiles/ca.key'))
    // },
    proxy: {
      '/api': {
        target: config.serverUrl,
        changeOrigin: true,
        rewrite: path => path,
      },
      '/uploads': {
        target: config.serverUrl,
        changeOrigin: true,
        rewrite: path => path,
      }
    }
  },
  esbuild: {
    treeShaking: true,
    minify: true
  }
});