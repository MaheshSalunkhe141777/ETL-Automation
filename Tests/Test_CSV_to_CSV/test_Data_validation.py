import pytest
import pandas as pd


def test_Data_validation():
 df1 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Source.csv")
 df2 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Target.csv")

 # pd.testing.assert_frame_equal(df1,df2)
 diff = df1.compare(df2)
 assert diff.empty