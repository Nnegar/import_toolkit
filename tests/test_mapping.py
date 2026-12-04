import pandas as pd
from toolkit.mapping import apply_mapping


MAPPING = {"E-mail": "email",
           "Nome": "first_name",
           "Cognome": "last_name",
           "Ruolo": "role"}


def test_mapping_rename_and_reports():
    df = pd.DataFrame([{"E-mail": "a@x.com",
                    "Nome": "Anna",
                    "Ruolo": "viewer",
                    "Telefono": "123"}])

    renamed_df, mapping_report = apply_mapping(df, MAPPING)
    assert sorted(renamed_df.columns) == ["Telefono","email","first_name","role"]
    assert mapping_report.unmapped == ["Telefono"]
    assert mapping_report.missing_required == []
    assert mapping_report.missing_optional == ["last_name"]
    
    
def test_missing_role_column():
    df = pd.DataFrame([{"E-mail": "a@x.com", "Nome": "Anna", "Telefono": "123"}])
    renamed_df, mapping_report = apply_mapping(df, MAPPING)
    assert mapping_report.missing_required == ["role"]