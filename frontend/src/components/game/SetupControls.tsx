"use client";
import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

interface Props {
  onStart: () => void;
}

export default function SetupControls({ onStart }: Props) {
  const [stack, setStack] = useState(10000);
  const [started, setStarted] = useState(false);

  return (
    <div className="flex items-center gap-2 mb-3">
      <label className="font-medium">Stacks</label>
      <Input
        type="number"
        value={stack}
        onChange={(e) => setStack(parseInt(e.target.value))}
        className="w-24"
      />
      <Button variant="outline">Apply</Button>
      <Button
        variant="destructive"
        onClick={() => {
          setStarted(true);
          onStart();
        }}
      >
        {started ? "Reset" : "Start"}
      </Button>
    </div>
  );
}
