<script setup lang="ts">
defineProps<{
  active: boolean
  blinking: boolean
}>()
</script>

<template>
  <div
    class="lamp"
    :class="{
      active,
      blinking
    }"
  />
</template>

<style scoped>
.lamp {
  width: 16px;
  height: 16px;
  border-radius: 50%;
  background: gray;
}

.active {
  background: gold;
  box-shadow: 0 0 12px gold;
}

.blinking {
  animation: blink .2s infinite;
}

@keyframes blink {
  0% { opacity:1; }
  50% { opacity:0.2; }
  100% { opacity:1; }
}
</style>