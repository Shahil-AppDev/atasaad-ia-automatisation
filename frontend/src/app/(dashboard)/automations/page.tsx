export const metadata = { title: "Automations | TikFlow AI" };

export default function AutomationsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Automations</h1>
        <p className="text-muted-foreground">Manage your n8n workflow automations</p>
      </div>
      <div className="bg-card border border-border rounded-xl p-8 text-center text-muted-foreground">
        Automation workflows will appear here.
      </div>
    </div>
  );
}
