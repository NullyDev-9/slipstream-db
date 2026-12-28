# Contributing

Submit small changes with evidence for every new claim.

## Game records

1. Use a stable launcher-qualified ID. Never reuse a Steam app ID for another launcher.
2. Separate observed facts from reports and hypotheses.
3. Record the exact game build, operating system, verification date, and evidence source.
4. Add only settings and values verified in the named game build. Leave unsupported fields empty.
5. Describe failed or unavailable checks. Do not turn absence of evidence into a negative claim.
6. Keep personal paths, account IDs, saves, logs, screenshots with private data, and configuration contents out of the database.

## Recommendations

State the condition, evidence, expected tradeoff, and supported setting names. Do not claim a performance gain without a repeatable measurement and its test conditions. Do not submit commands, scripts, executable paths, plugins, or write instructions.

## Validation

Run `python3 validation/validate.py` before opening a pull request. CI runs the same validator. Keep JSON small, bounded, and valid against the relevant schema.

## Reports

Contributions are explicit and opt-in. Remove personal information before sharing a report. A report is not a verified result until maintainers review its evidence.
