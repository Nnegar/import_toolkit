from toolkit.reader import load_users
from toolkit.pandas_reader import load_users_df,records_from_df

def test_empty_lines(tmp_path):
    path = tmp_path / "users_with_empty_line.csv"
    path.write_text(
        'email,first_name,last_name,role\n'
        'giulia.verdi@example.com,Giulia,Verdi,viewer\n'
        'anna.rossi@example.com,Anna,Rossi,admin\n'
        '\n'
        'not-an-email,Marco,Bianchi,viewer'
    )
    csv_pairs, csv_errors = load_users(path)
    df_pairs, df_errors = records_from_df(load_users_df(path))
    assert  df_pairs == csv_pairs
    assert  [e.line for e in csv_errors] == [5]
    assert [e.line for e in df_errors] == [5]
    assert df_errors[0].reason == "email: invalid format 'not-an-email'"