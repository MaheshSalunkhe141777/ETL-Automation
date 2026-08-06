import pytest
from Utils.db_utils import run_sql_query_for_validation

def test_Data_Validation():
    source = f''' select * from DimCustomer order by CustomerKey'''
    target  = f''' select * from Dimcustomer_Target order by CustomerKey'''

    source_data = run_sql_query_for_validation(source)
    target_data = run_sql_query_for_validation(target)

    assert source_data == target_data