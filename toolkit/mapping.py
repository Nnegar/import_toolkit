from dataclasses import dataclass
import pandas as pd


REQUIRED = {'email',"role"}
OPTIONAL = {"first_name","last_name"}

@dataclass(frozen=True)
class MappingReport:
    unmapped: list[str]
    missing_required: list[str]
    missing_optional: list[str]
    
def apply_mapping(df:pd.DataFrame, mapping: dict[str,str]) -> tuple[pd.DataFrame, MappingReport]:

    unmapped = sorted(column for column in df.columns if column not in mapping )
    provided = {mapping[column] for column in df.columns if column in mapping}
    missing_required = sorted(REQUIRED - provided)
    missing_optional = sorted(OPTIONAL - provided)   
    renamed_df = df.rename(columns=mapping)
    
    report = MappingReport(
        unmapped=unmapped,
        missing_required=missing_required,
        missing_optional=missing_optional
    )
    
    return renamed_df , report