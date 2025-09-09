# @dataclass entities
from dataclasses import dataclass
from typing import List, Dict, Any
from datetime import datetime
from uuid import UUID

@dataclass
class HandEntity:
    id: UUID
    created_at: datetime
    stack_setting: List[Dict[str, Any]]
    dealer: int
    small_blind: int
    big_blind: int
    hole_cards: Dict[int, str]
    board_cards: List[str]
    actions: str
    short_actions: str
    result: Dict[int, int]
