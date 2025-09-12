"use client";
import { Card } from "@/components/ui/card";

const sampleHands = [
  {
    id: "39b5999a",
    dealer: 3,
    actions: ["P1 folds", "P2 raises 40", "P3 calls"],
    winnings: { "P4": 600 },
  },
  {
    id: "20136838",
    dealer: 5,
    actions: ["P1 checks", "P2 bets 100"],
    winnings: { "P2": 800 },
  },
];

export default function HandHistory() {
  return (
    <div className="flex flex-col gap-2">
      <h2 className="font-bold text-lg mb-2">Hand history</h2>
      <div className="overflow-y-auto h-[90%] space-y-2">
        {sampleHands.map((hand) => (
          <Card key={hand.id} className="p-2 bg-blue-100">
            <p className="text-xs font-mono">Hand #{hand.id}</p>
            <p className="text-xs">Dealer: Player {hand.dealer}</p>
            <p className="text-xs">Actions: {hand.actions.join(", ")}</p>
            <p className="text-xs">Winnings: {JSON.stringify(hand.winnings)}</p>
          </Card>
        ))}
      </div>
    </div>
  );
}
