import pytest
import pandas as pd


def test_count_validation():
 df1 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Source.csv")
 df2 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Target.csv")

 source_count = len(df1)
 Target_count = len(df2)

 assert source_count == Target_count