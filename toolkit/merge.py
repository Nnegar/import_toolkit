from dataclasses import dataclass
import pandas as pd
import re

@dataclass(frozen=True)
class MergeReport:
    users_without_group: list[str]
    unknown_emails_in_groups: list[str]
    conflicting_group_emails: list[str]
    
    
def merge_groups(users_df, groups_df)->tuple[pd.DataFrame, MergeReport]:
    groups_df['email'] = groups_df['email'].str.strip().str.lower()
    groups_df = groups_df.drop_duplicates()
    mask = groups_df["email"].duplicated(keep=False)
    conflicting_group_emails = sorted(set(groups_df["email"][mask]))
    groups_df = groups_df[~mask]   
    user_emails = set(users_df["email"])
    unknown_emails_in_groups = sorted(set(groups_df["email"])-user_emails)
    users_without_group = user_emails - set(groups_df["email"])
    users_without_group= sorted(users_without_group - set(conflicting_group_emails))
    report = MergeReport(
        users_without_group=users_without_group,
        unknown_emails_in_groups=unknown_emails_in_groups,
        conflicting_group_emails=conflicting_group_emails
                         )
    merged_df = users_df.merge(groups_df, how="left", on="email", validate="m:1")
    merged_df["group"] = merged_df["group"].fillna("")
    
    return merged_df, report