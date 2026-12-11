# Time and token usage: No Service Defined ticket report

Usage for the Claude chat that sorted 797 Metro State TDX tickets into 12 categories and built the report. The tickets were logged under "INTERNAL: Service Request (No Service Defined)" and created June 1 to December 1, 2026.

- **Date:** December 9, 2026
- **Model:** Claude Opus 5.5
- **Files produced:** `No Service Defined Ticket Report.html`, `No Service Defined Ticket Categories.tsv`

## Time

| Measure | Value |
|---|---|
| First clock reading | 3:20 PM Central |
| Report finished | 3:27 PM Central (about 7 minutes in) |
| Usage check | 3:29 PM Central |
| **Total elapsed** | **8 minutes 44 seconds** |

This is elapsed time, including any pauses between messages.

## Tokens

Measured over 26 requests.

| Type | Tokens |
|---|---:|
| New material taken in (tickets, instructions, messages) | 293,922 |
| Written by Claude | 48,695 |
| **New tokens** | **342,617** |
| Earlier material re-read at each step | 6,741,145 |
| **Total** | **7,083,762** |

Re-read tokens count at about a tenth of the normal input rate, so the new-token figure is the better measure of the work done.

## Where the usage went

| Group | Share | What it covers |
|---|---:|---|
| Metro Data (TDX) | 40.0% | Reading ticket titles and descriptions |
| Claude's instructions | 37.6% | Standing guidance and tool list, re-read at every step |
| Files and commands | 19.2% | Saving categories and reasons, checking totals, building the report |
| Conversation | 2.2% | Messages, replies and Claude's thinking |
| Everything else | 1.2% | Small items such as the task list |

Shares weigh each kind of token by its relative cost. They add up to slightly more than 100% because of rounding.

## Limits of these numbers

- The token totals are measured. The split between groups is an estimate, because usage is metered per request and not per tool.
- The totals stop at the usage check. They leave out the usage summary itself and this file.
