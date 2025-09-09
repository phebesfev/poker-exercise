# raw SQL repository pattern
import json
from typing import List, Dict, Any
from .db import get_pool
from .models import HandEntity

class HandRepository:
    async def ensure_schema(self):
        pool = await get_pool()
        async with pool.acquire() as conn:
            # You can also read sql/init.sql and execute if you want
            await conn.execute("""
            CREATE TABLE IF NOT EXISTS hands (
              id UUID PRIMARY KEY,
              created_at TIMESTAMPTZ DEFAULT now(),
              stack_setting JSONB NOT NULL,
              dealer INTEGER,
              small_blind INTEGER,
              big_blind INTEGER,
              hole_cards JSONB,
              board_cards JSONB,
              actions TEXT,
              short_actions TEXT,
              result JSONB
            );""")

    async def save_hand(self, hand: HandEntity):
        pool = await get_pool()
        async with pool.acquire() as conn:
            await conn.execute(
                """
                INSERT INTO hands(id, created_at, stack_setting, dealer, small_blind, big_blind, hole_cards, board_cards, actions, short_actions, result)
                VALUES($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11)
                """,
                str(hand.id),
                hand.created_at,
                json.dumps(hand.stack_setting),
                hand.dealer,
                hand.small_blind,
                hand.big_blind,
                json.dumps(hand.hole_cards),
                json.dumps(hand.board_cards),
                hand.actions,
                hand.short_actions,
                json.dumps(hand.result),
            )

    async def list_hands(self, limit: int = 100) -> List[Dict[str, Any]]:
        pool = await get_pool()
        async with pool.acquire() as conn:
            rows = await conn.fetch(
                "SELECT id, created_at, stack_setting, dealer, small_blind, big_blind, hole_cards, board_cards, actions, short_actions, result FROM hands ORDER BY created_at DESC LIMIT $1",
                limit,
            )
            return [dict(r) for r in rows]
