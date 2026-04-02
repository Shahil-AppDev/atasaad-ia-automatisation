"use client";

import { cn } from "@/lib/utils";

const workflows = [
  { name: "Daily Script Gen", status: "running" },
  { name: "Auto Publisher", status: "running" },
  { name: "Trend Scraper", status: "paused" },
  { name: "Analytics Sync", status: "running" },
  { name: "Hashtag Optimizer", status: "error" },
];

const statusStyles: Record<string, string> = {
  running: "bg-green-500",
  paused: "bg-yellow-500",
  error: "bg-destructive",
};

export function AutomationStatus() {
  return (
    <div className="bg-card border border-border rounded-xl p-5">
      <h2 className="font-semibold mb-4">Workflow Status</h2>
      <div className="space-y-3">
        {workflows.map(({ name, status }) => (
          <div key={name} className="flex items-center justify-between">
            <span className="text-sm">{name}</span>
            <div className="flex items-center gap-2">
              <span className={cn("w-2 h-2 rounded-full", statusStyles[status])} />
              <span className="text-xs text-muted-foreground capitalize">{status}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
