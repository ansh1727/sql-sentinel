import pandas as pd
from pathlib import Path
from datetime import datetime, timezone
from db_connection import get_connection

def read_sql(conn, query):
    cursor = conn.cursor()
    cursor.execute(query)

    df = pd.DataFrame(
        cursor.fetchall(),
        columns=cursor.column_names
    )

    df.columns = df.columns.str.lower()

    cursor.close()
    return df

def discover_tables(conn):
    return read_sql(conn, """
        SELECT table_name, table_type
        FROM information_schema.tables
        WHERE table_schema = DATABASE()
        AND table_type = 'BASE TABLE'
        ORDER BY table_name
    """)

def discover_columns(conn):
    df = read_sql(conn, """
        SELECT table_schema AS database_name,
               table_schema AS schema_name,
               table_name, column_name,
               column_type AS data_type,
               ordinal_position,
               is_nullable = 'YES' AS is_nullable
        FROM information_schema.columns
        WHERE table_schema = DATABASE()
        ORDER BY table_name, ordinal_position
    """)

    return df

def discover_keys(conn):
    return read_sql(conn, """
        SELECT table_name, column_name,
               constraint_name,
               ordinal_position,
               referenced_table_name,
               referenced_column_name
        FROM information_schema.key_column_usage
        WHERE table_schema = DATABASE()
        AND (
            constraint_name = 'PRIMARY'
            OR referenced_table_name IS NOT NULL
        )
    """)

def build_schema_metadata(conn):
    df = discover_columns(conn)
    keys = discover_keys(conn)

    pk = keys[keys["constraint_name"] == "PRIMARY"]
    fk = keys[keys["referenced_table_name"].notna()]

    cols = ["table_name", "column_name"]

    pairs = list(zip(df["table_name"], df["column_name"]))

    df["is_primary_key"] = pd.Series(pairs).isin(
        list(pk[cols].itertuples(index=False, name=None))
    )

    df["is_foreign_key"] = pd.Series(pairs).isin(
        list(fk[cols].itertuples(index=False, name=None))
    )

    sensitive = "email|phone|salary|password|token|ssn|aadhaar"

    df["is_sensitive"] = df["column_name"].str.contains(
        sensitive, case=False, regex=True
    )

    df["is_nullable"] = df["is_nullable"].astype(bool)
    df["captured_at"] = datetime.now(timezone.utc)

    df.insert(0, "column_metadata_id", range(1, len(df) + 1))

    return df


def discover_indexes(conn):
    df = read_sql(conn, """
        SELECT table_schema AS database_name,
               table_schema AS schema_name,
               table_name, index_name, index_type,
               GROUP_CONCAT(
                   COALESCE(column_name, '[expression]')
                   ORDER BY seq_in_index
               ) AS indexed_columns,
               non_unique = 0 AS is_unique
        FROM information_schema.statistics
        WHERE table_schema = DATABASE()
        GROUP BY table_schema, table_name,
                 index_name, index_type, non_unique
        ORDER BY table_name, index_name
    """)

    df["is_unique"] = df["is_unique"].astype(bool)

    df["index_definition"] = (
        df["index_name"] + " (" +
        df["indexed_columns"] + ")"
    )

    df["captured_at"] = datetime.now(timezone.utc)

    df.insert(0, "index_id", range(1, len(df) + 1))

    return df

if __name__ == "__main__":
    conn = get_connection()

    try:
        tables = discover_tables(conn)
        schema = build_schema_metadata(conn)
        indexes = discover_indexes(conn)
        keys = discover_keys(conn)

        print("Tables:", len(tables))
        print("Columns:", len(schema))
        print("Primary key columns:", schema["is_primary_key"].sum())
        print("Foreign key columns:", schema["is_foreign_key"].sum())
        print("Indexes:", len(indexes))
        print(schema.shape)
        print(indexes.shape)
        print(schema["column_metadata_id"].is_unique)
        print(indexes["index_id"].is_unique)
        print(schema.isnull().sum().sum())
        print(indexes.isnull().sum().sum())
        print(schema.loc[
            schema["is_primary_key"],
            ["table_name", "column_name"]
        ])
        print(schema.loc[
            schema["is_sensitive"],
            ["table_name", "column_name"]
        ])
        print(indexes[
            ["table_name", "index_name", "indexed_columns"]
        ])

        path = Path("data/generated/metadata")
        path.mkdir(parents=True, exist_ok=True)

        schema.to_csv(path / "schema_metadata.csv", index=False)
        indexes.to_csv(path / "index_metadata.csv", index=False)

        keys.to_csv(path / "key_relationships.csv", index=False)
        tables.to_csv(path / "table_metadata.csv", index=False)



    finally:
        conn.close()

def discover_keys(conn):
    return read_sql(conn, """
        SELECT table_name, column_name,
               constraint_name,
               ordinal_position,
               referenced_table_schema,
               referenced_table_name,
               referenced_column_name
        FROM information_schema.key_column_usage
        WHERE table_schema = DATABASE()
        AND (
            constraint_name = 'PRIMARY'
            OR referenced_table_name IS NOT NULL
        )
    """)