<script setup lang="ts">
import { ref } from 'vue'
import type { Item } from '../types'

const props = defineProps<{
  items: Item[]
}>()

const currentIndex = ref(0)
const spinning = ref(false)

function sleep(ms: number) {
  return new Promise(resolve => setTimeout(resolve, ms))
}

async function spin() {
  if (spinning.value) return

  spinning.value = true

  const duration = 2000
  const interval = 100

  const start = Date.now()

  while (Date.now() - start < duration) {
    currentIndex.value =
      (currentIndex.value + 1) % props.items.length

    await sleep(interval)
  }

  currentIndex.value = Math.floor(
    Math.random() * props.items.length
  )

  spinning.value = false
}
</script>

<template>
  <div class="roulette">
    <div
      v-for="(item, i) in items"
      :key="item.id"
      class="item"
      :class="{ active: i === currentIndex }"
    >
      <img :src="'/img/' + item.img" />
      <span>{{ item.name }}</span>
    </div>

    <button @click="spin">
      Крутить
    </button>
  </div>
</template>

<style scoped>
.roulette {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.item {
  display: flex;
  gap: 12px;
  align-items: center;
  padding: 8px;
  border: 1px solid #ddd;
}

.item img {
  width: 80px;
  height: 80px;
  object-fit: cover;
}

.active {
  border-color: gold;
  background: #fff7d6;
}
</style>