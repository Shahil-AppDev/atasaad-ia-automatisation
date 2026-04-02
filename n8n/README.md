# n8n Workflows

## Import Instructions

1. Open n8n at http://localhost:5678
2. Go to **Workflows** → **Import from file**
3. Import each `.json` file from this directory

## Workflows

| File | Description | Trigger |
|------|-------------|---------|
| `video-generation.json` | AI script generation pipeline | Webhook POST `/webhook/video-generation` |
| `scheduled-publisher.json` | Publishes scheduled videos every 6h | Cron schedule |

## Environment Variables in n8n

Set these in **Settings → Variables**:

| Variable | Value |
|----------|-------|
| `BACKEND_URL` | `http://backend:8000` |
| `N8N_WEBHOOK_SECRET` | Same value as in `.env` |

## Webhook URL Format

```
http://n8n:5678/webhook/{workflow-path}
```
