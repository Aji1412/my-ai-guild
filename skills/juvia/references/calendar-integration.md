# Juvia — Calendar & Auto-Reminder Integration

## 1. Zero-Token Local Cron (PC / Hermes)
Run daily at 08:00 via cron (`crontab -e`):
```bash
0 8 * * * cd ~/fairy-tail-guild && python3 scripts/juvia/check_reminders.py --days 1 --export-ics schedule/fairy_tail_events.ics
```

## 2. Mobile Calendar Sync (.ics)
Import `schedule/fairy_tail_events.ics` into Google Calendar or Apple Calendar. Every event automatically includes a **VALARM `-P1D` (H-1 / 24h before deadline)**.

## 3. Direct Google Calendar CLI (When Plugin Connected)
When the `google-calendar` OAuth plugin is connected in Antigravity, Juvia uses `gcalendar` CLI directly to create/update competition events and H-1 reminders without manual `.ics` import.
