
import duckdb
from export_gold import DB_PATH, OUTPUT_DIR, GOLD_TABLES


def main():
    con = duckdb.connect(DB_PATH, read_only=True)

    try:
        for table in GOLD_TABLES:
            output_file = OUTPUT_DIR / f"{table}.parquet"

            # 1. Check if the exported file exists
            if not output_file.is_file():
                raise FileNotFoundError(
                    f"Missing export file: {output_file}"
                )

            # 2. Calculate source table row count
            source_count = con.execute(
                f"SELECT COUNT(*) FROM main.{table}"
            ).fetchone()[0]

            # 3. Calculate exported Parquet row count
            export_count = con.execute(
                "SELECT COUNT(*) FROM read_parquet(?)",
                [output_file.as_posix()]
            ).fetchone()[0]

            # 4. Validate row count reconciliation
            if source_count != export_count:
                raise ValueError(
                    f"Row count mismatch for {table}: "
                    f"Source={source_count}, Export={export_count}"
                )

            # 5. Check for empty tables
            if source_count == 0:
                raise ValueError(
                    f"Empty Gold table: {table}"
                )

            # 6. Print successful validation
            print(
                f"PASS: {table} | "
                f"Source: {source_count} | "
                f"Export: {export_count}"
            )

        print("-" * 60)
        print(f"All {len(GOLD_TABLES)} Gold exports validated successfully.")

    finally:
        con.close()


if __name__ == "__main__":
    main()
