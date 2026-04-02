"use client";

const videos = [
  { title: "5 AI Tools You Need in 2026", views: "284K", status: "published", date: "2h ago" },
  { title: "How I Make $10K/Month on TikTok", views: "91K", status: "published", date: "6h ago" },
  { title: "The Secret to Viral Hooks", views: "—", status: "scheduled", date: "Tomorrow 9AM" },
  { title: "TikTok Algorithm Explained", views: "—", status: "processing", date: "In queue" },
];

const badgeStyles: Record<string, string> = {
  published: "bg-green-500/10 text-green-500",
  scheduled: "bg-blue-500/10 text-blue-500",
  processing: "bg-yellow-500/10 text-yellow-500",
};

export function RecentVideos() {
  return (
    <div className="bg-card border border-border rounded-xl p-5">
      <h2 className="font-semibold mb-4">Recent Videos</h2>
      <div className="overflow-x-auto">
        <table className="w-full text-sm">
          <thead>
            <tr className="text-muted-foreground border-b border-border">
              <th className="text-left pb-3 font-medium">Title</th>
              <th className="text-left pb-3 font-medium">Views</th>
              <th className="text-left pb-3 font-medium">Status</th>
              <th className="text-left pb-3 font-medium">Date</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-border">
            {videos.map(({ title, views, status, date }) => (
              <tr key={title} className="hover:bg-secondary/50 transition-colors">
                <td className="py-3 pr-4 font-medium">{title}</td>
                <td className="py-3 pr-4 text-muted-foreground">{views}</td>
                <td className="py-3 pr-4">
                  <span className={`px-2 py-0.5 rounded-full text-xs font-medium capitalize ${badgeStyles[status]}`}>
                    {status}
                  </span>
                </td>
                <td className="py-3 text-muted-foreground">{date}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
