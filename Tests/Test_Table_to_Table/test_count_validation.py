import pytest
from Utils.db_utils import run_sql_query_for_validation

def test_count_check():
    source_query = f'''
          select count(*) from DimCustomer '''
    Target_query = f'''
          select count(*) from Dimcustomer_Target '''
    source_count = run_sql_query_for_validation(source_query)
    Target_count = run_sql_query_for_validation(Target_query)

    assert source_count == Target_count







# @pytest.mark.parametrize('Source_Table,Target_Table',
#                          [
#                              ('DimCustomer','Dimcustomer_Target'),
#                              ('Product_Source','Product_Target')
#                          ])
# def test_count_check_for_multiple_tables(Source_Table,Target_Table):
#     source_query = f'''
#           select count(*) from {Source_Table} '''
#     Target_query = f'''
#           select count(*) from {Target_Table} '''
#     source_count = run_sql_query_for_validation(source_query)
#     Target_count = run_sql_query_for_validation(Target_query)
#
#     assert source_count == Target_count




