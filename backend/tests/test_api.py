import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from src.app.main import app
import src.app.poker_service as ps
from src.app.repository import HandRepository

# ---------------- Fixture -----------------
@pytest_asyncio.fixture
async def async_client(monkeypatch):
    # Mock async DB methods
    async def mock_save_hand(self, hand):
        return None

    async def mock_list_hands(self, limit=50):
        return []

    monkeypatch.setattr(HandRepository, "save_hand", mock_save_hand)
    monkeypatch.setattr(HandRepository, "list_hands", mock_list_hands)

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client

# ---------------- Test -----------------
@pytest.mark.asyncio
async def test_create_and_list_hand(async_client, monkeypatch):
    # Mock compute_winloss
    monkeypatch.setattr(ps, "compute_winloss", lambda stacks, holes, board: {"0": 100, "1": -100})

    payload = {
        "stack_setting": [
            {"index": 0, "name": "p0", "stack": 2000},
            {"index": 1, "name": "p1", "stack": 2000},
        ],
        "dealer": 0,
        "small_blind": 0,
        "big_blind": 1,
        "hole_cards": {"0": "AhKd", "1": "9c9d"},
        "board_cards": ["5c", "6d", "7h", "Ts", "2c"],
        "actions": "p0:bet 100; p1:call 100",
        "short_actions": "b100 c100",
    }

    # Test POST
    response = await async_client.post("/hands", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["result"] == {"0": 100, "1": -100}

    # Test GET
    response2 = await async_client.get("/hands")
    assert response2.status_code == 200
    hands = response2.json()
    assert isinstance(hands, list)
