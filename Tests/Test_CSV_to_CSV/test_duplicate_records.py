import pytest
import pandas as pd

def test_duplicate_validation():
    # 1. Load the data
    df2 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Target.csv")

    # 2. Find duplicates in the CustomerKey column
    # subset identifies the column, keep=False marks all occurrences of a duplicate as True
    duplicate_rows = df2[df2.duplicated(subset=['CustomerKey'], keep=False)]

    # 3. Assert that the count of duplicate rows is zero
    assert duplicate_rows.empty                                                    