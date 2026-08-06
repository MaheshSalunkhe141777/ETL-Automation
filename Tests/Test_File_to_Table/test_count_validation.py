import pytest
import pandas as pd
from Utils.db_utils import run_sql_query_for_validation


def test_count_validation():
    source_df1 = pd.read_csv(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\File_to_Table\Customer_Source_file.csv")

    csv_count = len(source_df1)

    target_table = f'''select count(*) from Dimcustomer_Target'''
    target_table_count = run_sql_query_for_validation(target_table)

    assert csv_count == target_table_count[0][0]

