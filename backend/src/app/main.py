# src/app/main.py
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from uuid import UUID, uuid4
from datetime import datetime, timezone
from .db import init_db_pool
from .repository import HandRepository
from .models import HandEntity
from . import poker_service

DATABASE_DSN = os.getenv("DATABASE_DSN", "postgresql://postgres:postgres@db:5432/postgres")
app = FastAPI(title="Poker Exercise API")
repo = HandRepository()


class HandIn(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    stack_setting: List[Dict[str, Any]]
    dealer: int
    small_blind: int
    big_blind: int
    hole_cards: Dict[str, str]
    board_cards: List[str] = []
    actions: str
    short_actions: str


@app.on_event("startup")  # optional, could replace with lifespan
async def startup():
    await init_db_pool(DATABASE_DSN)
    await repo.ensure_schema()


# Using lifespan events instead of deprecated on_event
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db_pool(DATABASE_DSN)
    await repo.ensure_schema()
    yield
    # Optionally: close DB pool here if needed

app.router.lifespan_context = lifespan


@app.post("/hands", status_code=201)
async def create_hand(payload: HandIn):
    try:
        starting_stacks = [p.get("stack", 0) for p in payload.stack_setting]

        max_idx = max((int(k) for k in payload.hole_cards.keys()), default=-1)
        hole_list = [payload.hole_cards.get(str(i), "") for i in range(max_idx + 1)]

        payoffs = poker_service.compute_winloss(starting_stacks, hole_list, payload.board_cards)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid hand data: {e}")

    hand_entity = HandEntity(
        id=payload.id,
        created_at=datetime.now(timezone.utc),  # timezone-aware UTC
        stack_setting=payload.stack_setting,
        dealer=payload.dealer,
        small_blind=payload.small_blind,
        big_blind=payload.big_blind,
        hole_cards=payload.hole_cards,
        board_cards=payload.board_cards,
        actions=payload.actions,
        short_actions=payload.short_actions,
        result=payoffs,
    )

    await repo.save_hand(hand_entity)
    return {"id": str(payload.id), "result": payoffs}


@app.get("/hands")
async def list_hands(limit: int = 50):
    rows = await repo.list_hands(limit)
    return rows
