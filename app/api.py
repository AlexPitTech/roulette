from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload
from sse_starlette.sse import EventSourceResponse
import asyncio
from pydantic import BaseModel
import json


from app.container import get_db
from app.models import Category

router = APIRouter()

# list of subscribers
subscribers = {}


@router.get("/categories")
async def get_categories(db: Session = Depends(get_db)):
    categories = (
        db.query(Category)
        .options(joinedload(Category.items))
        .all()
    )

    result = []

    for category in categories:
        result.append(
            {
                "id": category.id,
                "name": category.name,
                "items": [
                    {
                        "id": item.id,
                        "name": item.name,
                        "img": item.img,
                    }
                    for item in category.items
                ],
            }
        )

    return {
        "data": {
            "categories": result
        },
        "status": "Ok",
        "error": None,
    }


class Item(BaseModel):
    winner: list[int]

@router.post("/roulette")
async def roulette(
    game_id: int,
    winner: Item,
    category_id: int | None = None,
):
    message = {
        "event": "roulette",
        "game_id": game_id,
        "category_id": category_id,
        "winner": winner.winner,
    }

    for gs in subscribers.get(game_id, []):
        await gs.put(json.dumps(message))

    return {"ok": True}


@router.get("/stream")
async def stream(
    game_id: int,
):
    queue = asyncio.Queue()

    if game_id not in subscribers:
        subscribers[game_id] = []

    gs = subscribers.get(game_id, [])
    gs.append(queue)

    async def event_generator():
        try:
            while True:
                data = await queue.get()
                yield {
                    "event": "status",
                    "data": data
                }
        except asyncio.CancelledError:
            try:
                gsc = subscribers.get(game_id, [])
                gsc.remove(queue)

                if not subscribers[game_id]:
                    del subscribers[game_id]
            except Exception as e:
                yield {
                    "event": "status",
                    "data": {
                        "event": "error",
                        "data": "Internal server error"
                    }
                }
        except Exception as e:
            print(f"Ошибка в SSE генераторе 2: {e}")
            yield {"event": "error", "data": "Internal server error"}

    return EventSourceResponse(event_generator())
