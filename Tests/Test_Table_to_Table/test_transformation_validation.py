import pytest
from Utils.db_utils import run_sql_query_for_validation

@pytest.mark.parametrize('Product_id',[
      101,102,103,104
                    ])
def test_transformation_testing(Product_id):
    query = f''' 
               select CAST(Product_Price AS DECIMAL (18,2))* CAST(Quntity AS INT) from Product_Source where Product_id = {Product_id}
                       '''
    source_table = run_sql_query_for_validation(query)

    query_2 = f''' select CAST(Total_Price AS DECIMAL) from Product_Target where Product_id = {Product_id}
               '''
    target_table = run_sql_query_for_validation(query_2)
    assert source_table == target_table
    