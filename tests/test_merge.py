from toolkit.merge import merge_groups, MergeReport
import pandas as pd

# Synthetic sample: anna = one group, marco = exact duplicate,
# giulia = conflicting groups, luca = no group, ghost = not a user.
USERS = pd.DataFrame({"email": ["anna@x.com", "marco@x.com", "giulia@x.com", "luca@x.com"]})
GROUPS = pd.DataFrame([
    {"email": "anna@x.com", "group": "Sales"},
    {"email": "marco@x.com", "group": "IT"},
    {"email": "marco@x.com", "group": "IT"},
    {"email": "giulia@x.com", "group": "Sales"},
    {"email": "giulia@x.com", "group": "IT"},
    {"email": "ghost@x.com", "group": "Sales"},
])

def test_report_lists_each_problem():
    _ , report = merge_groups(USERS,GROUPS)
    assert report == MergeReport(
        users_without_group=['luca@x.com'],
        unknown_emails_in_groups=['ghost@x.com'],
        conflicting_group_emails=['giulia@x.com']
    )
    
    
def test_merged_groups_per_user():
    merged_df, _ = merge_groups(USERS,GROUPS)    
    assert list(zip(merged_df["email"],merged_df["group"])) == [("anna@x.com", "Sales"), 
                                                                ("marco@x.com", "IT"), 
                                                                ("giulia@x.com", ""), 
                                                                ("luca@x.com", "")]
    
def test_each_user_once_in_order():
    merged_df, _ = merge_groups(USERS,GROUPS)
    assert list(merged_df["email"]) == list(USERS["email"])

