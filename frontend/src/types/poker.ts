export type ActionType = "FOLD" | "CHECK" | "CALL" | "BET" | "RAISE" | "ALLIN";

export interface Player {
  id: number;
  name: string;
  stack: number;
  hand?: string; // e.g. "AsKd"
}

export interface Action {
  playerId: number;
  type: ActionType;
  amount?: number;
}

export interface Hand {
  id: string;
  dealer: number;
  smallBlind: number;
  bigBlind: number;
  players: Player[];
  actions: Action[];
  winnings?: Record<number, number>;} // {playerId: winnings}