import pytest
from Utils.db_utils import run_sql_query_for_validation

@pytest.fixture
def db_validation():
    return run_sql_query_for_validation()