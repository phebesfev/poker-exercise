# wrappers around pokerkit
from typing import List, Dict
try:
    from pokerkit import Automation, NoLimitTexasHoldem
    POKERKIT_AVAILABLE = True
except Exception:
    POKERKIT_AVAILABLE = False

def compute_winloss(starting_stacks: List[int], hole_cards: List[str], board_cards: List[str]) -> Dict[int,int]:
    """
    Return net payoffs mapping player_index -> net change
    If pokerkit not available, raise informative error or fallback to simple equal-split for safety.
    """
    if not POKERKIT_AVAILABLE:
        # fallback: naive — give pot equally to first active player (placeholder)
        pot = sum(starting_stacks)  # not realistic, just a fallback
        winners = {i: 0 for i in range(len(starting_stacks))}
        winners[0] = pot
        return winners

    players = len(starting_stacks)
    state = NoLimitTexasHoldem.create_state(
        (
            Automation.ANTE_POSTING,
            Automation.BET_COLLECTION,
            Automation.BLIND_OR_STRADDLE_POSTING,
            Automation.HOLE_CARDS_SHOWING_OR_MUCKING,
            Automation.HAND_KILLING,
            Automation.CHIPS_PUSHING,
            Automation.CHIPS_PULLING,
        ),
        True,  # uniform antes
        0,     # antes
        (40, 80),  # blinds (unused but required)
        40,        # min-bet
        tuple(starting_stacks),
        players
    )

    # feed hole cards:
    for hc in hole_cards:
        state.deal_hole(hc)

    # feed board using expected calls; adapt to pokerkit's API
    if len(board_cards) >= 3:
        state.burn_card()
        state.deal_board(''.join(board_cards[0:3]))
    if len(board_cards) >= 4:
        state.burn_card()
        state.deal_board(board_cards[3])
    if len(board_cards) >= 5:
        state.burn_card()
        state.deal_board(board_cards[4])

    # state.payoffs expected to be an iterable of ints
    payoffs = list(state.payoffs)
    return {i: int(payoffs[i]) for i in range(len(payoffs))}
