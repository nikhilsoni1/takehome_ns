import duckdb

def init_duckdb(filename: str = ":memory:"):
    con = duckdb.connect(filename)
    return con