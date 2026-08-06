import pytest

from Utils.db_utils import run_sql_query_for_validation


def test_duplicate_value():
    query =  f'''
           select ScenarioKey,count(*) from DimScenario group by ScenarioKey having count(*) 
          > 1 '''

    result = run_sql_query_for_validation(query)
    assert result == []





@pytest.mark.parametrize('Primary_key,Table_name',
                         [
                             ('ScenarioKey', 'DimScenario'),
                             ('CustomerKey', 'DimCustomer')

                         ])
def test_duplicate_value_from_multiple_tables(Primary_key,Table_name):
    query = f'''select  {Primary_key},count(*) from {Table_name} group by  {Primary_key} 
    having count(*) > 1'''

    result = run_sql_query_for_validation(query)
    assert  result == []