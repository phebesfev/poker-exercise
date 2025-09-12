"use client";
import { Button } from "@/components/ui/button";

interface Props {
  onAction: (msg: string) => void;
}

export default function ActionPanel({ onAction }: Props) {
  return (
    <div className="flex gap-2 flex-wrap justify-center mt-2">
      <Button variant="secondary" onClick={() => onAction("Player folds")}>Fold</Button>
      <Button variant="secondary" onClick={() => onAction("Player checks")}>Check</Button>
      <Button variant="secondary" onClick={() => onAction("Player calls")}>Call</Button>
      <Button variant="outline" onClick={() => onAction("Player bets 20")}>Bet 20</Button>
      <Button variant="outline" onClick={() => onAction("Player raises 40")}>Raise 40</Button>
      <Button variant="destructive" onClick={() => onAction("Player goes ALL IN")}>ALLIN</Button>
    </div>
  );
}
