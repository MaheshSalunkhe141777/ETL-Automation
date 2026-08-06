import pytest
from Utils.db_utils import run_sql_query_for_validation


def test_null_valu_in_column():
    query = f'''
             select * from Dimcustomer_Target where CustomerKey is null'''

    Target_result = run_sql_query_for_validation(query)

    assert Target_result == []





@pytest.mark.parametrize('Primary_key,Target_Table',
                         [
                             ('Product_id', 'Product_Target'),
                             ('CustomerKey', 'Dimcustomer_Target')

                         ])
def test_duplicate_value_from_multiple_tables(Primary_key,Target_Table):
    query = f'''
                 select * from {Target_Table} where {Primary_key} is null'''

    Target_result = run_sql_query_for_validation(query)

    assert Target_result == []