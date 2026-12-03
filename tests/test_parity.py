from toolkit.reader import load_users
from toolkit.pandas_reader import load_users_df,records_from_df
import pytest

@pytest.fixture
def sample_users_for_parity_test(tmp_path):
    path = tmp_path / "users.csv"
    path.write_text(
        "email,first_name,last_name,role\n"
        "giulia.verdi@example.com,Giulia,Verdi,viewer\n"
        "  anna.rossi@example.com  ,Anna,Rossi,"
    )
    return path


def test_parity_load_users(sample_users_for_parity_test):
    csv_pairs, csv_errors = load_users(sample_users_for_parity_test)
    df_pairs, df_errors = records_from_df(load_users_df(sample_users_for_parity_test))
    assert  df_pairs == csv_pairs
    assert  df_errors == csv_errors
    



    