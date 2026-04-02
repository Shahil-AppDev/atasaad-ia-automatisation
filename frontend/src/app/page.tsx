import Link from "next/link";
import { ArrowRight, Zap, Video, BarChart3, Bot } from "lucide-react";

const features = [
  { icon: Bot, title: "AI Script Generation", description: "GPT-4 powered scripts tailored to your niche and audience." },
  { icon: Video, title: "Auto Publishing", description: "Schedule and publish directly to TikTok via n8n workflows." },
  { icon: Zap, title: "Redis-Powered Queue", description: "High-throughput job processing for bulk content operations." },
  { icon: BarChart3, title: "Analytics Dashboard", description: "Track views, engagement, and ROI across all your accounts." },
];

export default function HomePage() {
  return (
    <main className="min-h-screen bg-background">
      <nav className="border-b border-border px-6 py-4 flex items-center justify-between max-w-7xl mx-auto">
        <span className="text-xl font-bold text-primary">TikFlow AI</span>
        <div className="flex gap-4">
          <Link href="/auth/login" className="text-sm text-muted-foreground hover:text-foreground transition-colors">
            Log in
          </Link>
          <Link
            href="/auth/register"
            className="text-sm bg-primary text-primary-foreground px-4 py-2 rounded-md hover:opacity-90 transition-opacity"
          >
            Get Started
          </Link>
        </div>
      </nav>

      <section className="max-w-7xl mx-auto px-6 py-24 text-center">
        <div className="inline-flex items-center gap-2 bg-primary/10 text-primary text-sm px-3 py-1 rounded-full mb-6">
          <Zap className="w-3.5 h-3.5" /> AI-Powered TikTok Automation
        </div>
        <h1 className="text-5xl md:text-7xl font-bold tracking-tight mb-6">
          Scale TikTok content
          <br />
          <span className="text-primary">on autopilot</span>
        </h1>
        <p className="text-xl text-muted-foreground max-w-2xl mx-auto mb-10">
          Generate, schedule, and publish viral TikTok videos using AI — fully automated with n8n workflows and real-time analytics.
        </p>
        <div className="flex gap-4 justify-center">
          <Link
            href="/auth/register"
            className="flex items-center gap-2 bg-primary text-primary-foreground px-6 py-3 rounded-lg font-medium hover:opacity-90 transition-opacity"
          >
            Start for free <ArrowRight className="w-4 h-4" />
          </Link>
          <Link
            href="/dashboard"
            className="flex items-center gap-2 border border-border px-6 py-3 rounded-lg font-medium hover:bg-secondary transition-colors"
          >
            View demo
          </Link>
        </div>
      </section>

      <section className="max-w-7xl mx-auto px-6 py-20">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {features.map(({ icon: Icon, title, description }) => (
            <div key={title} className="bg-card border border-border rounded-xl p-6 hover:border-primary/50 transition-colors">
              <div className="w-10 h-10 bg-primary/10 rounded-lg flex items-center justify-center mb-4">
                <Icon className="w-5 h-5 text-primary" />
              </div>
              <h3 className="font-semibold mb-2">{title}</h3>
              <p className="text-sm text-muted-foreground">{description}</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
