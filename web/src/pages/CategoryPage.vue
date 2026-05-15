<script setup lang="ts" xmlns="http://www.w3.org/1999/html">
import {onMounted, ref, watch} from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { fetchCategories } from './../api/categories'
import {startRoulette, useSSE} from './../api/events'
import type { Category } from '../types'
import SlotMachine from './../components/SlotMachine.vue'

const router = useRouter()
const route = useRoute()

const category = ref<Category | null>(null)
const winners = ref<number[] | null>(null)

const { lastEvent } = useSSE();


watch(
  lastEvent,
    async (event) => {
    if (!event) return;

    if (event.category_id !== category.value?.id){
      console.error('SSE event received with another category:', event)
    } else if (event.event === 'roulette') {
      console.debug("SSE event received:", event);
      winners.value = (event.winner);
    } else {
      console.error("Unknown SSE event received:", event);
    }
  },
  {
    deep: true,
  }
);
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

async function onSpinButtonClick(winners: number[] | null) {
  if (!winners) return

  try {
    console.debug(`Winner calculated: ${JSON.stringify(winners)}`)

    await startRoulette({
      gameId: 1,
      categoryId: category.value?.id,
      winner: winners,
    });

  } catch (error) {
    console.error(error);
  }
}

</script>

<template>
  <div class="page" v-if="category">
    <h1>{{ category.name }}</h1>

    <button @click="goBack">Назад</button>
    <br/>
    <br/>
    <SlotMachine :items="category.items" :winners="winners" :on-spin="onSpinButtonClick"/>
  </div>
</template>

<style scoped>
.page {
  padding: 30px;
}
</style>