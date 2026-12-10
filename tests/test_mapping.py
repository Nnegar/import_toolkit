import pandas as pd
from toolkit.mapping import apply_mapping


MAPPING = {"E-mail": "email",
           "Nome": "first_name",
           "Cognome": "last_name",
           "Ruolo": "role"}

DUPLICATE_MAPPING={"E-mail": "email",
                   "Email aziendale": "email",
                    "Nome": "first_name",
                    "Cognome": "last_name",
                    "Ruolo": "role"
    
}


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
    assert mapping_report.duplicate_targets == []
    
    
def test_missing_role_column():
    df = pd.DataFrame([{"E-mail": "a@x.com", "Nome": "Anna", "Telefono": "123"}])
    _ , mapping_report = apply_mapping(df, MAPPING)
    assert mapping_report.missing_required == ["role"]
    
    
def test_duplicate_mapping():
    df = pd.DataFrame([{"E-mail": "a@x.com","Email aziendale" : "A@azienda.com", "Nome": "Anna", "Telefono": "123", "Ruolo": "viewer"}])
    renamed_df, mapping_report = apply_mapping(df, DUPLICATE_MAPPING)
    assert sorted(renamed_df.columns) == ["Telefono","email","email","first_name","role"]
    assert mapping_report.duplicate_targets == ["email"]