import pytest
import pandas as pd


def test_count_validation():
    target_path = r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\JSON_file\DIM_Customer_Target.json"


    df2_target = pd.read_json(target_path)
    duplicate_count = df2_target[df2_target.duplicated(subset=["CustomerKey"],keep = False)]

    assert duplicate_count.isnull
