# Wildberries to Telegram Daily Report

Public portfolio case: an AI-assisted automation that collects Wildberries seller analytics for the previous day and sends a compact daily report to Telegram.

This repository is a sanitized public version. It does not contain customer data, API tokens, Telegram chat IDs, production server details, private source code, or real sales reports.

## Case Summary

Business task:

- Automate a daily seller report for Wildberries.
- Use the previous day's order analytics.
- Send a compact `vendor article - order count` report to Telegram.
- Run the workflow automatically every morning.

My role:

- Clarified the reporting goal and expected output format.
- Compared several Wildberries API paths and rejected the endpoint that did not match the customer's dashboard numbers.
- Helped build and test the Python automation with an AI coding agent.
- Moved the workflow to a VPS and configured scheduled execution.
- Checked the output against the customer's reference report before delivery.

Tools used:

- Python
- Wildberries Statistics API
- Wildberries Seller Analytics API
- Telegram Bot API
- Cron
- VPS
- OpenClaw / Codex as AI coding assistant

Result:

- A working daily workflow was assembled and tested.
- The report was delivered to multiple Telegram chats.
- The final logic used the Wildberries analytics endpoint that matched the customer's reference numbers.
- API rate limits were handled with batching and pauses.

## Important Technical Decision

The first tested API route did not match the numbers visible in the customer's Wildberries analytics dashboard. The implementation was corrected to use the Seller Analytics product history endpoint:

```text
POST https://seller-analytics-api.wildberries.ru/api/analytics/v3/sales-funnel/products/history
```

The production workflow used raw order data only to build the `vendor article -> nmId` mapping. The final order counts came from the analytics endpoint.

## Safety And NDA Notes

Not included in this public repository:

- Wildberries API tokens
- Telegram bot tokens
- Telegram chat IDs
- Customer Excel reports
- Real product articles and sales figures
- VPS IP address, login, or deployment secrets
- Private customer code or infrastructure details

The code in this repo is a simplified demo that documents the architecture and core logic without exposing private data.

## Repository Contents

- `src/report_builder.py` - formats a compact Telegram report.
- `src/demo_pipeline.py` - runs the demo pipeline on mock data.
- `demo/mock_wb_analytics.json` - safe mock analytics data.
- `.env.example` - environment variable names only, no values.

## Demo

Run locally:

```bash
python3 src/demo_pipeline.py
```

Expected output:

```text
Отчёт по заказам за 2026-04-21

арт 01 - 2
арт 02 - 1
арт 03 - 3
```

## Production Architecture

```text
Cron
  -> Python script
  -> Wildberries API
  -> analytics aggregation
  -> report formatter
  -> Telegram Bot API
  -> Telegram recipients
```

## Contact

Portfolio owner: Aleksandr Shevchenko  
Telegram: [@AlexShevchenko63](https://t.me/AlexShevchenko63)

