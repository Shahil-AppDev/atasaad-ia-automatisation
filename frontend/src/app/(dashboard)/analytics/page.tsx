export const metadata = { title: "Analytics | TikFlow AI" };

export default function AnalyticsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Analytics</h1>
        <p className="text-muted-foreground">Performance metrics across all accounts</p>
      </div>
      <div className="bg-card border border-border rounded-xl p-8 text-center text-muted-foreground">
        Analytics charts will appear here.
      </div>
    </div>
  );
}
