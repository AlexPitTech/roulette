import { createRouter, createWebHistory } from 'vue-router'
import IndexPage from './pages/IndexPage.vue'
import CategoryPage from './pages/CategoryPage.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      component: IndexPage
    },
    {
      path: '/category/:id',
      component: CategoryPage
    }
  ]
})

export default router