"use client";

import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";

const data = [
  { date: "Mon", views: 42000 }, { date: "Tue", views: 68000 },
  { date: "Wed", views: 55000 }, { date: "Thu", views: 91000 },
  { date: "Fri", views: 124000 }, { date: "Sat", views: 89000 },
  { date: "Sun", views: 143000 },
];

export function EngagementChart() {
  return (
    <div className="bg-card border border-border rounded-xl p-5">
      <h2 className="font-semibold mb-4">Weekly Views</h2>
      <ResponsiveContainer width="100%" height={220}>
        <AreaChart data={data}>
          <defs>
            <linearGradient id="viewsGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor="hsl(346 77% 49%)" stopOpacity={0.2} />
              <stop offset="95%" stopColor="hsl(346 77% 49%)" stopOpacity={0} />
            </linearGradient>
          </defs>
          <XAxis dataKey="date" tick={{ fontSize: 12 }} axisLine={false} tickLine={false} />
          <YAxis tick={{ fontSize: 12 }} axisLine={false} tickLine={false} tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`} />
          <Tooltip formatter={(v: number) => [`${(v / 1000).toFixed(1)}k views`]} />
          <Area type="monotone" dataKey="views" stroke="hsl(346 77% 49%)" fill="url(#viewsGrad)" strokeWidth={2} />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  );
}
