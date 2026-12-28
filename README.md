# slipstream-db

Open, declarative game knowledge for Slipstream. The application and database ship and update independently.

The database describes identifiers, launcher evidence, engine confidence, configuration evidence, settings known to the project, limitations, and provenance. It does not contain scripts, commands, plugins, executable paths, or arbitrary filesystem targets. Slipstream treats unsigned remote data as read-only information. Database claims never grant file-writing permission; the native helper must independently validate every operation.

## Layout

- `games/` contains launcher-qualified game records. Steam IDs use `steam:<appid>`.
- `engines/` contains evidence-based engine records.
- `hardware/` is reserved for documented hardware facts. It contains no user measurements.
- `recipes/` is reserved for reviewed, declarative recommendations. Recipes cannot run in the app without a separately reviewed native adapter.
- `reports/` is reserved for explicit, privacy-reviewed community reports.
- `schemas/` defines the supported data shape.
- `validation/` validates schemas, records, provenance, and prohibited fields.

Every factual claim must include evidence and a verification date. Unknown means unknown. Do not infer a graphics setting from engine detection or a filename.

## Licensing

Original factual database contributions use CC0-1.0. Third-party-derived material keeps its source license and attribution beside the data. Do not add game assets, executables, save data, private paths, credentials, or copied configuration files.

## Safety boundary

This repository is data only. Consumers must validate schemas, size, nesting, values, and provenance. Consumers must ignore remote write claims unless a separately reviewed native implementation independently allows that exact operation. Never treat this database as executable policy.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
