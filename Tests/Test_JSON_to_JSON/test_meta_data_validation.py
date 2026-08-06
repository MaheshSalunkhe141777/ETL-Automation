import pytest
import pandas as pd


def test_count_validation():
    source_path = r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\JSON_file\DIM_Customer_Source.json"
    target_path = r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\JSON_file\DIM_Customer_Target.json"

    df1_source = pd.read_json(source_path)
    df2_target = pd.read_json(target_path)

    source_columns = sorted(list(df1_source.columns))
    target_columns = sorted(list(df2_target.columns))

    assert source_columns == target_columns

