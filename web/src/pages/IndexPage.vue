<script setup lang="ts">
import {onMounted, ref, watch} from 'vue'
import {useRouter} from 'vue-router'
import {fetchCategories} from '../api/categories'
import type {Category} from '../types'
import CategoryLamp from '../components/CategoryLamp.vue'
import { startRoulette, useSSE } from './../api/events'

const router = useRouter()

const categories = ref<Category[]>([])
const activeCategory = ref<number | null>(null)
const blinking = ref(false)
const loading = ref(false)

const {lastEvent} = useSSE();

onMounted(async () => {
  const data = await fetchCategories()
  categories.value = data.data.categories
})

async function goToCategory(id: number) {
  return await router.push(`/category/${id}`)
}

function sleep(ms: number) {
  return new Promise(resolve => setTimeout(resolve, ms))
}

watch(
  lastEvent,
    async (event) => {
    if (!event) return;

    if (event.category_id){
      console.error('SSE event received with selected category:', event)
      await goToCategory(event.category_id)
    } else if (event.event === 'roulette') {
      console.log("SSE event received:", event);
      spinCategories(event.winner);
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

async function onSpinButtonClick() {
  try {
    const cats = categories.value
    const winner = cats[Math.floor(Math.random() * cats.length)];

    console.log(`Winner calculated: ${JSON.stringify(winner)}`)

    await startRoulette({
      gameId: 1,
      winner: [winner.id],
    });

  } catch (error) {
    console.error(error);
  }
}

async function spinCategories(winners: number[]) {
  if (loading.value) return

  const winnerId = winners[0]
  const winner = categories.value.find((c) => c.id === winnerId)

  if (!winner){
    return
  }

  loading.value = true
  blinking.value = true
  activeCategory.value = null

  const duration = 2000
  const interval = 100

  const start = Date.now()

  while (Date.now() - start < duration) {
    const random =
        categories.value[
            Math.floor(Math.random() * categories.value.length)
            ]

    activeCategory.value = random.id
    await sleep(interval)
  }

  blinking.value = false

  await sleep(500)

  activeCategory.value = winner.id

  await sleep(500)

  loading.value = false

  await goToCategory(winnerId)
}
</script>

<template>
  <div class="page">
    <h1>Категории</h1>

    <div class="list">
      <div
          v-for="cat in categories"
          :key="cat.id"
          class="category"
          @click="goToCategory(cat.id)"
      >
        <CategoryLamp
            :active="activeCategory === cat.id"
            :blinking="blinking"
        />

        <span>{{ cat.name }}</span>
      </div>
    </div>

    <button @click="onSpinButtonClick">
      Крутить
    </button>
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