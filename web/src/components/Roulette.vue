<script setup lang="ts">
import {onMounted, ref, watch} from 'vue'
import type {Item} from "../types";

const props = defineProps<{
  items: Item[]
  winners: number[]
  onSpin: (winners: number[]) => void
}>()

const emit = defineEmits<{
  (e: 'spin-start'): void
  (e: 'spin-end', winner: number): void
}>()

const rotation = ref(0)
const spinning = ref(false)

const wheelSheet = ref<Item[]>([])

const spinDuration = 5
const SLOT_MAIN_COUNT = 36
const SLOT_COUNT = SLOT_MAIN_COUNT + 1 // main + zero
const SLOT_ANGLE = 360 / SLOT_COUNT

/**
 * Цвета европейской рулетки
 */
const rouletteColors = [
  'green',
  'red', 'black', 'red', 'black', 'red', 'black',
  'red', 'black', 'red', 'black', 'black', 'red',
  'black', 'red', 'black', 'red', 'black', 'red',
  'red', 'black', 'red', 'black', 'red', 'black',
  'red', 'black', 'red', 'black', 'black', 'red',
  'black', 'red', 'black', 'red', 'black', 'red'
]

function slotStyle(index: number) {
  const angle = index * SLOT_ANGLE

  return {
    transform: `
      rotate(${angle}deg)
      translateY(-210px)
    `,
    background:
      rouletteColors[index] === 'red'
        ? '#c62828'
        : rouletteColors[index] === 'black'
        ? '#1b1b1b'
        : '#0d8b44'
  }
}

function onSpinButtonClick() {
  if (SLOT_MAIN_COUNT % props.items.length !== 0){
    console.error("Invalid items count!", props.items)
    return
  }

  props.onSpin([
      Math.floor(Math.random() * props.items.length),
      Math.floor(Math.random() * SLOT_MAIN_COUNT / props.items.length),
      Math.floor(Math.random() * 24) + 24,
  ])
}

function spin(wins: number[]) {
  if (spinning.value) return

  if (SLOT_MAIN_COUNT % props.items.length !== 0){
    console.error("Invalid items count!!", props.items)
    return
  }
  const multiplicity = SLOT_MAIN_COUNT / props.items.length

  if (wins.length != 3){
    console.error("Invalid winners count!", wins)
    return
  }

  console.debug("Wins: ", wins)

  spinning.value = true

  emit('spin-start')

  const targetIndex = wins[0] + multiplicity * wins[1]
  const extraSpins = wins[2]

  const targetRotation =
    extraSpins * 360 -
    targetIndex * SLOT_ANGLE
      // - SLOT_ANGLE / 2

  rotation.value += targetRotation
  console.debug("Rotation", rotation.value)

  setTimeout(() => {
    spinning.value = false
    emit('spin-end', targetIndex)

    /**
     * Сбрасываем rotation в эквивалентный угол,
     * чтобы не накапливались огромные числа
     */
    rotation.value = rotation.value % 360
  }, spinDuration * 1000)
}

onMounted(
  async () => {
    calcWheelSheet(props.items)
  }
)
watch(
  () => props.items,
  (items) => calcWheelSheet(items)
)

function calcWheelSheet(items: Item[]) {
    if (!items)
      return
    wheelSheet.value = [{id: 0, name: "0", img: null}]
    for (let i: number = 0; i < 6; i++) {
      wheelSheet.value.push(... items)
    }
}

watch(
  () => props.winners,
  (wins) => {
    if (!wins)
      return
    // можно автоматически крутить при смене winners
    spin(wins)
  }
)

</script>
<template>
  <div class="roulette-wrapper">
    <!-- Указатель -->
    <div class="pointer" />

    <!-- Колесо -->
    <div
      class="wheel"
      :style="{
        transform: `rotate(${rotation}deg)`,
        transition: spinning
          ? `transform ${spinDuration}s cubic-bezier(0.15, 0.8, 0.2, 1)`
          : 'none'
      }"
    >
      <div class="wheel-wrap">
        <div
          v-for="(item, index) in wheelSheet"
          :key="index"
          class="slot"
          :style="slotStyle(index)"
        >
          <img :src="`/img/${item.img}`" :alt="`${item.name}`" class="slot-image" />
        </div>
      </div>

      <div class="wheel-center" />
    </div>

    <button class="spin-button" @click="onSpinButtonClick" :disabled="spinning">
      {{ spinning ? 'Крутится...' : 'Крутить рулетку' }}
    </button>
  </div>
</template>
<style scoped>
.roulette-wrapper {
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 24px;
  padding: 30px;
  user-select: none;
}

.pointer {
  width: 0;
  height: 0;
  border-left: 18px solid transparent;
  border-right: 18px solid transparent;
  border-top: 35px solid #a1760d;
  z-index: 10;
  margin-bottom: -18px;
  filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.4));
}

.wheel {
  min-width: 480px;
  min-height: 480px;
  position: relative;
  .pie-chart {
  width: 200px;
  height: 200px;
  border-radius: 50%;
}
}

.slot {
  position: absolute;
  top:50%;
  left:50%;
  width: 32px;
  height: 32px;
  margin-left: -16px;
  margin-top: -29px;
  border-radius: 8px;
  transform-origin: center 29px;

  display: flex;
  justify-content: center;
  align-items: center;

  border: 1px solid rgba(255,255,255,0.15);
  overflow: hidden;
}

.slot-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 8px;
  background: white;
}

.wheel:before {
  content: '';
  display: block;
  position: absolute;
  left:-10px;
  top: -10px;
  width: 100%;
  height: 100%;
  background: #a1760d;
  padding: 10px;
  /* border: 10px solid #a1760d; */
  box-sizing: content-box;
  border-radius: 50%;
    box-shadow:
      inset 0 0 20px rgba(0,0,0,0.5),
      0 8px 30px rgba(0,0,0,0.35);
}
.wheel-wrap {
  position: relative;
  height: 480px;
  width: 480px;
  display: block;
  border-radius: 50%;
  background: #222;
  background: conic-gradient(
    #4caf50 0deg 9.73deg,
    #a61010 9.73deg 19.46deg,
    #000000 19.46deg 29.19deg,
    /* и так далее до 360deg */
  );
}

.wheel-center {
  position: absolute;
  left: 50%;
  top: 50%;
  width: 90px;
  height: 90px;
  transform: translate(-50%, -50%);
  border-radius: 50%;
  background:
    radial-gradient(circle, #f7d774 0%, #d4a62e 60%, #8f6b14 100%);
  box-shadow:
    inset 0 0 8px rgba(255,255,255,0.5),
    0 0 12px rgba(0,0,0,0.4);
}

.spin-button {
  border: none;
  padding: 14px 28px;
  border-radius: 12px;
  background: #0f62fe;
  color: white;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s;
}

.spin-button:hover:not(:disabled) {
  background: #0353e9;
}

.spin-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>