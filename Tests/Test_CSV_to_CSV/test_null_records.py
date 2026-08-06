import pytest
import pandas as pd


def test_Null_validation():
    df2 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Target.csv")

    null_counts = df2[df2['CustomerKey'].isnull()]

    assert null_counts.empty
