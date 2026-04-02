import { StatsCards } from "@/components/dashboard/stats-cards";
import { RecentVideos } from "@/components/dashboard/recent-videos";
import { AutomationStatus } from "@/components/dashboard/automation-status";
import { EngagementChart } from "@/components/dashboard/engagement-chart";

export const metadata = { title: "Dashboard | TikFlow AI" };

export default function DashboardPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Dashboard</h1>
        <p className="text-muted-foreground">Your automation performance overview</p>
      </div>
      <StatsCards />
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <EngagementChart />
        </div>
        <AutomationStatus />
      </div>
      <RecentVideos />
    </div>
  );
}
