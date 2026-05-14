import {ref, onMounted, onUnmounted, onBeforeUnmount} from "vue";
import { baseUrl } from "./common.ts";

type StartRouletteParams = {
  gameId: number;
  winner: number[];
  categoryId?: number;
};


export async function startRoulette({
  gameId,
  winner,
  categoryId,
}: StartRouletteParams): Promise<void> {

  const params = new URLSearchParams({
    game_id: gameId.toString(),
  });

  if (categoryId) {
    params.append("category_id", categoryId.toString());
  }

  const data = {
    winner: winner,
  };

  const response = await fetch(
    `${baseUrl}/roulette?${params.toString()}`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data), // Body must be a string
    }
  );

  if (!response.ok) {
    throw new Error(`Failed to start roulette: ${response.status}`);
  }
}

export function useSSE() {
  const started = ref(false);
  const lastEvent = ref<any>(null);

  let source: EventSource | null = null;

  onMounted(() => {
    source = new EventSource(`${baseUrl}/stream?game_id=1`);

    source.addEventListener("status", (event) => {
      const e = (event as MessageEvent);
      const data = JSON.parse(e.data)
      lastEvent.value = data;

      if (data.event === "roulette") {
        started.value = true;
      }
    });

    source.onerror = (err) => {
      console.error("SSE error", err);
    };
  });

  onUnmounted(() => {
    source?.close();
  });

  onBeforeUnmount(() => {
      source?.close();
  });

  return {
    started,
    lastEvent,
  };
}