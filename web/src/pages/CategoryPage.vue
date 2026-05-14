<script setup lang="ts" xmlns="http://www.w3.org/1999/html">
import { onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { fetchCategories } from './../api/categories'
import { useSSE } from './../api/events'
import type { Category } from '../types'
import SlotMachine from './../components/SlotMachine.vue'

const router = useRouter()
const route = useRoute()

const category = ref<Category | null>(null)

const { started } = useSSE();

onMounted(async () => {
  const id = Number(route.params.id)

  const data = await fetchCategories()

  category.value =
    data.data.categories.find(
      c => c.id === id
    ) || null
})

function goBack() {
  router.push(`/`)
}

</script>

<template>
  <div class="page" v-if="category">
    <h1>{{ category.name }}</h1>

    <button @click="goBack">Назад</button>
    <div v-if="started">
      Кто-то нажал START 🚀
    </div>
    <br/>
    <br/>
    <SlotMachine :items="category.items" />
  </div>
</template>

<style scoped>
.page {
  padding: 30px;
}
</style>