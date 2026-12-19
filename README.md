# Market & Macro Data Lakehouse

Local-first data engineering project modeling US equities/crypto bars (Alpaca) and archival macroeconomic vintages (FRED/ALFRED) with DuckDB, dbt, and Airflow—mirroring S3/Snowflake semantics at $0/month.

## Architecture
- **Ingestion:** Python + contract checks + lineage metadata
- **Lake / Storage:** Partitioned Parquet on local disk
- **Warehouse & Modeling:** DuckDB + dbt (staging, intermediate, marts)
- **Orchestration & CI:** Airflow via Docker Compose + GitHub Actions

## Key Engineering Decisions
1. **Point-in-time correctness:** TBD
2. **Idempotency & backfills:** TBD
3. **Schema drift policy:** TBD