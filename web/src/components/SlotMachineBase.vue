<template>
  <div class="slot-machine">
    <div class="machine">
      <div class="reels">
        <div
          v-for="(reel, index) in reels"
          :key="index"
          class="reel"
          :class="{ spinning }"
        >
          <img
            v-if="reel"
            :src="normalizeImage(reel.img)"
            :alt="reel.name"
          />
          <p>{{ reel?.name }}</p>
        </div>
      </div>

      <button
        class="spin-button"
        :disabled="spinning"
        @click="spin"
      >
        {{ spinning ? "Крутится..." : "Крутить" }}
      </button>

      <div v-if="resultMessage" class="result">
        {{ resultMessage }}
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref} from "vue";
import type { Item } from '../types'

const props = defineProps<{
  items: Item[]
}>()

console.dir()

const reels = ref<(Item | null)[]>([null, null, null]);
reels.value = [
    randomItem(),
    randomItem(),
    randomItem(),
  ];
const spinning = ref(false);
const resultMessage = ref("");

function normalizeImage(path: string): string {
  return `/img/${path}`;
}

function randomItem(): Item {
  const index = Math.floor(Math.random() * props.items.length);
  return props.items[index];
}

function spin() {
  if (spinning.value) return;

  spinning.value = true;
  resultMessage.value = "";

  const animationInterval = setInterval(() => {
    reels.value = [
      randomItem(),
      randomItem(),
      randomItem(),
    ];
  }, 100);

  setTimeout(() => {
    clearInterval(animationInterval);

    reels.value = [
      randomItem(),
      randomItem(),
      randomItem(),
    ];

    spinning.value = false;
    checkWin();
  }, 2500);
}

function checkWin() {
  const [a, b, c] = reels.value;

  if (!a || !b || !c) return;

  if (a.id === b.id && b.id === c.id) {
    resultMessage.value = `🎉 JACKPOT! Выпало: ${a.name}`;
  } else if (a.id === b.id || b.id === c.id || a.id === c.id) {
    resultMessage.value = "✨ Есть совпадение!";
  } else {
    resultMessage.value = "😢 Не повезло";
  }
}

</script>

<style scoped>
.slot-machine {
  max-width: 900px;
  margin: 40px auto;
  text-align: center;
  font-family: Arial, sans-serif;
}

.machine {
  margin-top: 30px;
}

.reels {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-bottom: 30px;
}

.reel {
  width: 220px;
  height: 280px;
  border: 4px solid #ddd;
  border-radius: 16px;
  padding: 10px;
  background: white;
  transition: transform 0.15s;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.reel.spinning {
  transform: scale(1.05);
}

.reel img {
  width: 100%;
  height: 200px;
  object-fit: contain;
}

.reel p {
  margin-top: 10px;
  font-weight: bold;
}

.spin-button {
  padding: 14px 32px;
  font-size: 20px;
  border: none;
  border-radius: 12px;
  background: #ff3d00;
  color: white;
  cursor: pointer;
}

.spin-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.result {
  margin-top: 25px;
  font-size: 28px;
  font-weight: bold;
}

.loading {
  font-size: 20px;
}
</style>