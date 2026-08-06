import pytest
import pandas as pd

def test_meta_data_validation():
  source_df1= pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Source.csv",nrows=0)
  target_df2 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Target.csv",nrows=0)


  source_columns =  sorted(source_df1.columns.tolist())
  target_columns =  sorted(target_df2.columns.tolist())

  assert len(source_columns) == len(target_columns)

  assert  source_columns == target_columns




