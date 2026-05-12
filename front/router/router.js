import { createRouter, createWebHistory } from 'vue-router'
import inicio from '../views/inicio.vue' // Asegúrate de que el nombre sea exacto

const routes = [
  {
    path: '/',
    name: 'inicio',
    component: inicio
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router