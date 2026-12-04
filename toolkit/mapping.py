from dataclasses import dataclass
import pandas as pd


REQUIRED = {'email',"role"}
OPTIONAL = {"first_name","last_name"}

@dataclass(frozen=True)
class MappingReport:
    unmapped: list[str]
    missing_required: list[str]
    missing_optional: list[str]
    duplicate_targets: list[str]
    
def apply_mapping(df:pd.DataFrame, mapping: dict[str,str]) -> tuple[pd.DataFrame, MappingReport]:

    unmapped = sorted(column for column in df.columns if column not in mapping )
    provided = {mapping[column] for column in df.columns if column in mapping}
    missing_required = sorted(REQUIRED - provided)
    missing_optional = sorted(OPTIONAL - provided)
    
    renamed_df = df.rename(columns=mapping)
    seen = {} 
    for col in renamed_df.columns:
        if col in seen:
            seen[col] +=1
        else:
            seen[col] = 1
    
    duplicate_targets = sorted(item for item in seen if seen[item]>1)
    
    report = MappingReport(
        unmapped=unmapped,
        missing_required=missing_required,
        missing_optional=missing_optional,
        duplicate_targets=duplicate_targets
    )
    
    return renamed_df , report