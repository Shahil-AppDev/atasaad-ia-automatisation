export const metadata = { title: "Videos | TikFlow AI" };

export default function VideosPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Videos</h1>
        <p className="text-muted-foreground">AI-generated and scheduled videos</p>
      </div>
      <div className="bg-card border border-border rounded-xl p-8 text-center text-muted-foreground">
        Your video queue will appear here.
      </div>
    </div>
  );
}
