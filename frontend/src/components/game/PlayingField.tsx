"use client";
import { useState } from "react";
import SetupControls from "./SetupControls";
import ActionPanel from "./ActionPanel";

export default function PlayingField() {
  const [logs, setLogs] = useState<string[]>([]);

  const addLog = (msg: string) => setLogs((prev) => [...prev, msg]);

  return (
    <div className="flex flex-col h-full border rounded-lg p-4 bg-white shadow">
      <h2 className="font-bold text-lg mb-2">Playing field log</h2>

      {/* Setup controls */}
      <SetupControls onStart={() => addLog("New hand started")} />

      {/* Log output */}
      <div className="flex-1 overflow-y-auto border p-2 bg-gray-100 rounded mb-2">
        {logs.map((line, i) => (
          <p key={i} className="text-sm">{line}</p>
        ))}
      </div>

      {/* Actions */}
      <ActionPanel onAction={addLog} />
    </div>
  );
}
