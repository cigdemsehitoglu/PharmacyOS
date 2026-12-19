# Reusable SQL data loading functions.

import pandas as pd
from sqlalchemy import text


def read_query(engine, query):
    return pd.read_sql_query(text(query), engine)