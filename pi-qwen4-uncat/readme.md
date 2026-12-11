# METRO IET Ticket Categorization — Session Usage

Task: manually categorize all 797 tickets in service **INTERNAL: Service Request
(No Service Defined)** for 06/01/2026–12/01/2026 into 12 human-defined
categories, verify completeness, and produce an HTML report.

## Time

| Segment | Session file (UTC) | Start | End | Duration |
|---|---|---|---|---|
| Session 1 (setup, sample read, batches 1–12, lines 1–480) | `01a25c85-2cf2-…` | 2026-12-09 20:36:01 | 2026-12-09 20:54:29 | **18 min 28 s** |
| Session 2 (batches 13–20, lines 481–797, verify, report) | `01a25c96-cec6-…` | 2026-12-09 20:55:16 | 2026-12-09 21:11:12 | **15 min 56 s** |
| **Total active processing** | | | | **≈ 34 min 24 s** (1 gap of ~47 s between sessions) |

Note: the conversation spans two session files — session 1 ran from a
mistyped cwd (`~/dev/pi-tes`), so its log lives under a different
sessions directory; it contains the first ~60% of the work (through JSONL line
480). Session 2 (cwd `~/dev/pi-test`) resumed from the compaction
summary and finished lines 481–797, verification, and the report.

## Token usage (from session logs)

| Segment | Assistant messages | Input tokens | Output tokens | Cache-read tokens |
|---|---|---|---|---|
| Session 1 | 55 | 94,790 | 33,892 | 1,726,136 |
| Session 2 | 66 | 159,147 | 72,081 | 2,154,708 |
| **Total** | **121** | **253,937** | **105,973** | **3,880,844** |

- Fresh (non-cached) tokens ≈ input + output = **359,910**
- Cache-read tokens (prompt-cache hits, billed at a reduced rate) = **3,880,844**
- Total tokens moved through the model ≈ **4,240,754**

Model: `qwen4:96k` via the `ollama` provider (reasoning off).

## Throughput

- 797 tickets read and categorized in ~34.4 min ≈ **23 tickets/min** (~2.6 s/ticket)
- 121 assistant turns, 137 tool calls total (62 bash, 49 codemode, 2 write,
  2 edit across both sessions)
- 20 read batches of ~40 tickets each, appended to `categorization.tsv` after
  every batch; final verification confirmed 797/797 unique IDs matched exactly

## Outputs

- `tickets_noservicedefined.jsonl` — 797 source tickets
- `categorization.tsv` — 797 assignments (ticket ID, category, reason)
- `categorization-report.html` — final report (counts, shares, examples, patterns)
