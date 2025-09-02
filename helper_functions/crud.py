# import duckdb
# import pandas as pd

def write_df_to_duckdb(con, df, table_name):
    con.register("temp_df", df)
    con.sql(f"CREATE OR REPLACE TABLE {table_name} AS SELECT * FROM temp_df")
    con.unregister("temp_df")