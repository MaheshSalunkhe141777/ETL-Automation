import pandas as pd
from Utils.read_file_utils import read_file
from Utils.validation_library_utils import count_valiadtion,duplicate,data_compare,null_check,schema_check
from Utils.db_utils import run_sql_query_for_validation

pd.set_option('display.max_columns',None)
pd.set_option('display.width',1000)

test_cases = pd.read_excel(r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Configs\test_cases.xlsx").query("execution_ind== 'Y'")

# print(test_cases)

for index,row in test_cases.iterrows():
    print(f"index is :", index)
    print("="*100)
    print(f"rows is :")
    print(row)
    # print("source type is", row['source_type'])
    # print("source path is", row['source_path'])
    #
    # print("="*100)
    #
    # print("target type is", row["target_type"])
    # print("target path is", row["target_path"])

    source = read_file(file_path=row['source_path'],
                       file_type=row['source_type'],
                       user_sep=row['user_sep'],
                       user_header=row['user_header'])
    # print(source)

    target = read_file(file_path=row['target_path'],
                       file_type=row['target_type'],
                       user_sep=row['user_sep'],
                       user_header=row['user_header']
                       )
    # print(target)



    count_valiadtion(source=source,target=target)
    duplicate(df=target,primerykey=row['primery_key'])
    data_compare(source=source,target=target)
    null_check(df=target,null_columns=row['null_columns'])
    schema_check(source=source,target=target)

