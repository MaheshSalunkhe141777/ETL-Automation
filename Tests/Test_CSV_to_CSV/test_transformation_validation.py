import pytest
import pandas as pd

def test_transformation_validation():
  source_df1= pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Source.csv")
  target_df2 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Target.csv")


  # print(source_df1.shape)
  # print(source_df1.info())
  print(source_df1.head(10))
  # print(source_df1.tail(5))