import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router.ts'

// Импорт глобальных общих стилей
import './assets/styles/style.scss';

createApp(App)
  .use(router)
  .mount('#app')
