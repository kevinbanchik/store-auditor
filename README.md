# Store Auditor

> Paste an online store URL. In about a minute, see what tracking it has, what's broken on the path to
> purchase, and what to fix first.

**Status:** in progress — see `docs/MILESTONES.md`.

## The problem

<!-- M7: 3-4 lines. Store owners pay for ads and analytics, but tracking often breaks silently
(e.g. add_to_cart never reaches GA4). Diagnosing it takes DevTools skills most owners don't have. -->

## Demo

<!-- M7: link + 2-minute video -->

## How it works

<!-- M7: diagram from docs/ARCHITECTURE.md + key decisions:
- deterministic detectors first, LLM only where it adds value
- heuristic navigation with an LLM agent as fallback, measured separately
- every finding must cite captured evidence (automatic check) -->

## Evaluation

<!-- M7: table with latest results over 30 manually verified stores -->

## Cost and latency

<!-- M7: avg duration, LLM calls, tokens, estimated cost per audit -->

## Limitations

<!-- M7: 3 pages only, no checkout, server-side events not visible, bot-protected stores -->

## Stack

Python · FastAPI · Playwright · Gemini · Postgres · React · TypeScript · Docker · Google Cloud Run · Cloudflare

Note: the LLM free tier may use inputs to improve the provider's products. This tool only processes public pages.
