"use client";

import { Video, Eye, TrendingUp, Zap } from "lucide-react";

const stats = [
  { label: "Videos Published", value: "142", delta: "+12 this week", icon: Video },
  { label: "Total Views", value: "2.4M", delta: "+18.3%", icon: Eye },
  { label: "Avg. Engagement", value: "6.8%", delta: "+0.4%", icon: TrendingUp },
  { label: "Active Workflows", value: "7", delta: "3 running now", icon: Zap },
];

export function StatsCards() {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      {stats.map(({ label, value, delta, icon: Icon }) => (
        <div key={label} className="bg-card border border-border rounded-xl p-5">
          <div className="flex items-center justify-between mb-3">
            <span className="text-sm text-muted-foreground">{label}</span>
            <div className="w-8 h-8 bg-primary/10 rounded-lg flex items-center justify-center">
              <Icon className="w-4 h-4 text-primary" />
            </div>
          </div>
          <p className="text-2xl font-bold">{value}</p>
          <p className="text-xs text-muted-foreground mt-1">{delta}</p>
        </div>
      ))}
    </div>
  );
}
