export interface Video {
  id: string;
  title: string;
  script: string;
  status: "draft" | "processing" | "scheduled" | "published" | "failed";
  tiktok_video_id?: string;
  views?: number;
  likes?: number;
  shares?: number;
  scheduled_at?: string;
  published_at?: string;
  created_at: string;
}

export interface Automation {
  id: string;
  name: string;
  n8n_workflow_id: string;
  status: "active" | "paused" | "error";
  trigger_type: "schedule" | "webhook" | "manual";
  last_run_at?: string;
  next_run_at?: string;
  created_at: string;
}

export interface Account {
  id: string;
  tiktok_user_id: string;
  username: string;
  display_name: string;
  avatar_url: string;
  followers_count: number;
  connected_at: string;
}

export interface ApiError {
  detail: string;
  status_code: number;
}
