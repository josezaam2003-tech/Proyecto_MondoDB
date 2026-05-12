import { createApp } from 'vue'
import App from './App.vue'
import router from '../router/router'   

createApp(App).mount('#app')
App.use (router)
App.mount('#app')
