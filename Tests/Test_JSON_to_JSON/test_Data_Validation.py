import pytest
import pandas as pd

def test_count_validation():
    source_path = r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\JSON_file\DIM_Customer_Source.json"
    target_path = r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\JSON_file\DIM_Customer_Target.json"

    df1_source = pd.read_json(source_path)
    df2_target = pd.read_json(target_path)

    diff = df1_source.compare(df2_target)

    assert diff.empty


