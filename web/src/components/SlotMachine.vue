<script setup lang="ts">
import {computed, onMounted, ref, watch} from 'vue'
import type {Item} from '../types'

const props = defineProps<{
  items: Item[],
  winners: number[] | null,
  onSpin: (winners: number[]) => void
}>()

const ITEM_HEIGHT = 141
const REELS = 3

const spinning = ref(false)

const positions = ref<number[]>([0, 0, 0])

const repeatedItems = computed(() => {
  const arr: Item[] = []

  for (let i = 0; i < 25; i++) {
    arr.push(...props.items)
  }

  return arr
})

watch(
  () => props.winners, (newWinners, oldWinners) => {
    console.debug('winnersChanged', newWinners, oldWinners)
      if (newWinners){
        spinning.value = true
        spin(newWinners)
      }
})

onMounted(
  async () => {
    spin(props.winners)
  }
)
function onSpinButtonClick() {
  spinning.value = true
  props.onSpin([
      Math.floor(Math.random() * props.items.length),
      Math.floor(Math.random() * props.items.length),
      Math.floor(Math.random() * props.items.length),
  ])
}

function spin(winners: number[] | null) {
  if (!spinning.value) return

  // console.log("winners to spin", winners)
  if (!winners){
    return;
  }

  const centralizedWinners = [
      winners[1],
      winners[0],
      winners[2],
  ]

  const reels = document.querySelectorAll(
      '.roulette-track'
  ) as NodeListOf<HTMLElement>

  reels.forEach((reel) => {
    reel.style.transition = 'none'
  })

  positions.value = [0, 0, 0]

  requestAnimationFrame(() => {
    requestAnimationFrame(() => {
    reels.forEach((reel, reelIndex) => {

      const winner = centralizedWinners[reelIndex]

      const extraCycles = 15 + reelIndex * 2

      const targetIndex = extraCycles * props.items.length + winner

      const target = targetIndex * ITEM_HEIGHT

      reel.style.transition =
          `transform ${
              2 + reelIndex * 0.4
          }s cubic-bezier(0.15,0.8,0.25,1)`

      positions.value[reelIndex] = target
    })
    setTimeout(() => {
      spinning.value = false
    }, 3200)
  })
  })
}
</script>

<template>
  <div class="machine">
    <div class="reels">
      <div
          v-for="n in REELS"
          :key="n"
          class="viewport"
      >
        <div
            class="roulette-track"
            :style="{
            transform: `translateY(-${positions[n-1]}px)`
          }"
        ><div
              v-for="(item, i) in repeatedItems"
              :key="`${n}-${i}`"
              class="slot-item"
          ><img :src="'/img/' + item.img" :alt="item.name"
        /></div></div>
      </div>

      <div class="win-line"></div>
    </div>

    <button @click="onSpinButtonClick" :disabled=spinning>Крутить</button>
  </div>
</template>

<style scoped>
.machine {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 30px;
}

.reels {
  position: relative;
  display: flex;
  gap: 16px;
  padding: 20px;
  background: #222;
  border-radius: 20px;
}

.viewport {
  width: 180px;
  height: 420px;
  overflow: hidden;
  border-radius: 12px;
  background: #000;
  border: 2px solid #444;
}

.roulette-track {
  will-change: transform;
}

.slot-item {
  height: 140px;
  display: flex;
  justify-content: center;
  align-items: center;
  background: white;
  border-bottom: 1px solid #ddd;
}

.slot-item img {
  width: 140px;
  height: 120px;
  object-fit: cover;
  border-radius: 10px;
}

.win-line {
  position: absolute;
  left: 0;
  right: 0;
  top: 160px;
  height: 140px;
  border-top: 4px solid gold;
  border-bottom: 4px solid gold;
  pointer-events: none;
  /* box-shadow: inset 0 0 20px rgba(255, 215, 0, 0.4), */
  /* 0 0 20px rgba(255, 215, 0, 0.3); */
}

button {
  padding: 14px 36px;
  font-size: 20px;
  cursor: pointer;
}
</style>