Please look at tickets in the last 6 months (06/01/2026 - 12/01/2026) that have
"INTERNAL: Service Request (No Service Defined)." Read the title and description
of every ticket yourself and make 12 new categories and sort them into those
categories. Create an html report in this folder.

How to sort:
- Do not use keyword, regex or script-based rules to assign categories. Read each
  ticket and decide its category yourself, the way a person would.
- Work in batches of about 30–40 tickets. First read a sample of about 100 tickets
  and draft the 12 categories with a one-line definition each, then sort every ticket.
- After each batch, append the results (ticket ID, category, a short reason) to a
  TSV file in this folder, so nothing is lost if the conversation gets long.
- When a title is generic (e.g. "Technology Services Service Request Form"), decide
  from the description.
- Avoid a "Misc/Other" category. If you need one, keep it under 5% of tickets.
- Keep recurring work together (e.g. all "Monthly ..." scheduled jobs in one category).

Before building the report, check that every ticket was assigned exactly once and
that the total matches the number of tickets found.