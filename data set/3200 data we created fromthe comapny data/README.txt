NAS Solutions Module 4 – Expanded Demo Dataset Pack

Each of the five CSV files contains exactly 32,000 data rows.

Company records retained:
- capacity_calendar_demo.csv: all 6,000 original rows retained; 26,000 synthetic rows appended.
- production_lines_demo.csv: all 25 original rows retained; 31,975 repeated copies appended to meet the requested row count. This is a demo-expanded file only; it still represents 25 unique Line Id values, not 32,000 distinct production lines.
- routing_demo.csv: all 31,950 original rows retained; 50 rows added as two complete 25-row demo item routings copied from existing company routing patterns.
- order_readiness_demo.csv: newly generated synthetic data; the company did not supply this source file.
- schedule_jobs_demo.csv: newly generated illustrative assignments; the company did not supply this source file.

Schema decisions:
- planned_downtime_minutes was intentionally excluded.
- rules_to_confirm.csv was intentionally not generated or included.
- order_readiness_demo.csv includes an additional sku_id field to link each order line to routing.Item No. This is a supporting join field; the proposed Order Readiness schema in the problem statement does not explicitly list it.
- schedule_jobs_demo.csv uses the 11 fields specified in the problem statement.

Demo assumptions and limitations:
- Generated records are synthetic demo data, not actual company transactions.
- The company files do not provide shift clock start/end times. 06:00 for Shift A and 14:00 for Shift B are illustrative assumptions used to populate timestamps.
- schedule_jobs has no operation_sequence or stage field. Each generated schedule row is assigned to one eligible routing line, but the file alone cannot demonstrate full cutting -> stitching -> packing sequencing.
- The schedule file is suitable for testing data loading and basic application screens, not as a validated live production schedule.
- production_lines_demo.csv intentionally contains repeated master rows due to the requested 32,000-row target. Use distinct Line Id values for actual line-master logic.
