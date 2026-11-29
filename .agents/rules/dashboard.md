---
description: Dashboard GCS UI confirm vs select rules
globs:
  - dashboard/**
alwaysApply: false
---

# Dashboard

- Localhost Vite React UI on `:8080`. Proxies `/api` and `/ws` to the backend; `/hls` to MediaMTX.
- Operator must explicitly **Confirm selected** / **Reject selected**. Clicking a video box or table row only selects — it must never confirm a spray.
- Kill / people-pets hold / RTL controls stay available; do not hide pump-off paths.
- Preflight banner is not legal advice; do not imply FAA authorization from SITL or `GET /preflight`.
- Prefer existing compact dark operator layout in `dashboard/src/style.css`. See `docs/dashboard.md`.
- HLS: use hls.js when `Hls.isSupported()`; native `video.src` only when hls.js cannot attach.
