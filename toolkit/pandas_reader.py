import pandas as pd
from toolkit.reader import RowError, UserRecord, parse_row


def load_users_df(path) -> pd.DataFrame:
    df = pd.read_csv(
        path,
        dtype=str,
        keep_default_na=False
    )
    df["line"] = df.index + 2
    df["email"] = df["email"].str.strip().str.lower()
    df["first_name"] = df["first_name"].str.strip()
    df["last_name"] = df["last_name"].str.strip()
    df["role"] = df["role"].str.strip().str.lower()
    return df


def records_from_df(df: pd.DataFrame)->tuple[list[tuple[int, UserRecord]],list[RowError]]:
    pairs=[]
    errors=[]
    dict_list = df.to_dict(orient="records")
    for row in dict_list:
        try:
            pairs.append((row["line"],parse_row(row)))
        except ValueError as e:
            errors.append(RowError(line=row["line"],reason=str(e)))
    return pairs,errors