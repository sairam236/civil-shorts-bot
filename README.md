# Civil Daily Shorts bot – Sairam Studios

Every night GitHub Actions renders 10 civil / site / QS / estimation Shorts
(Senior QS Babu teaches Junior QS Priya, Telugu · Hindi · English voices) and uploads
them to YouTube, scheduled to go live at **02:30 AM IST**.

- `queue/<date>/` – scripts waiting to be published (oldest first)
- `done/<date>/uploaded.json` – what went up, with video IDs
- `stats.json` – views per language (used to choose next week's language mix)
- `writer/` – topic bank, script helpers, weekly writing instructions
- `engine/` – the renderer and voice code
- Secrets needed: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`
- Manual run: Actions → Daily civil Shorts → Run workflow
