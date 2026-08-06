import pytest
from Utils.db_utils import run_sql_query_for_validation
from Utils.file_utils import extract_columns_from_mapping_doc


def test_meta_data():
    query = f''' SELECT COLUMN_NAME 
        FROM information_schema.columns 
        WHERE table_name = 'DimScenario'
             '''
    raw_source_columns = run_sql_query_for_validation(query)

    source_columns = [col[0] for col in raw_source_columns]

    target_columns = extract_columns_from_mapping_doc('DimScenario')


    assert sorted(source_columns) == sorted(target_columns)


#For multiple tables
@pytest.mark.parametrize('Tables',
                         [('DimScenario'),('DimReseller')])
def test_multiple_table_meta_data(Tables):
    query = f'''
             SELECT COLUMN_NAME 
        FROM information_schema.columns 
        WHERE table_name =   '{Tables}' '''
    row_source_column = run_sql_query_for_validation(query)
    source_column = [row[0] for row in row_source_column]

    target_column = extract_columns_from_mapping_doc(Tables)

    assert sorted(source_column) == sorted(target_column)