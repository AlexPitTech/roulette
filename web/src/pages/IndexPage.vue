<script setup lang="ts">
import {onMounted, ref, watch} from 'vue'
import {useRouter} from 'vue-router'
import {fetchCategories} from '../api/categories'
import type {Category, Item} from '../types'
import Roulette from '../components/Roulette.vue'
import { startRoulette, useSSE } from './../api/events'

const router = useRouter()

const categories = ref<Category[]>([])
const items = ref<Item[]>([])
const winners = ref<number[]>([])

const {lastEvent} = useSSE();

onMounted(async () => {
  const data = await fetchCategories()
  categories.value = data.data.categories
  buildItems()
})

function buildItems() {
  items.value = []
  items.value.push(... categories.value.map((c) => {
      return { id: c.id, name: c.name, img: c.items[0]?.img || 'robocop.webp'};
  }))
}

async function goToCategory(id: number) {
  return await router.push(`/category/${id}`)
}

function winnerHasBeenChosen(winner: number){
  return router.push(`/category/${winner}`)
}

watch(
  lastEvent,
    async (event) => {
    if (!event) return;

    if (event.category_id){
      console.error('SSE event received with selected category:', event)
      await goToCategory(event.category_id)
    } else if (event.event === 'roulette') {
      console.debug("SSE event received:", event);
      winners.value = event.winner;
    } else {
      console.error("Unknown SSE event received:", event);
    }

    // Если нужно запускать только на конкретный тип:
    // if (event.type === "spin") {
    //   props.callbackSpin();
    // }
  },
  {
    deep: true,
  }
);

async function onSpinButtonClick(winners: number[] | null) {
  if (!winners) return

  try {
    console.debug(`Winner calculated: ${JSON.stringify(winners)}`)

    await startRoulette({
      gameId: 1,
      winner: winners,
    });

  } catch (error) {
    console.error(error);
  }
}


</script>

<template>
  <div class="page">
    <h1>Категории</h1>
    <div class="list">
        <Roulette :items="items" :winners="winners" :on-spin="onSpinButtonClick" :navigate="goToCategory" :after-spin="winnerHasBeenChosen"/>
    </div>
  </div>
</template>

<style scoped>
.page {
  padding: 30px;
}

.list {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-bottom: 24px;
}

.category {
  display: flex;
  gap: 12px;
  cursor: pointer;
  align-items: center;
  padding: 12px;
  border: 1px solid #ddd;
}
</style>