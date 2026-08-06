import pandas as pd
pd.set_option('display.max_columns',None)
pd.set_option('display.width',1000)


def read_file(file_path,file_type,user_sep,user_header):
    file_type = file_type.lower()
    if file_type == 'csv':
        df = pd.read_csv(file_path)
    elif file_type == 'excel':
        df = pd.read_excel(file_path)
    elif file_type == 'text':
        df = pd.read_text(file_path)
    elif file_type == 'parquet':
        df = pd.read_parquet(file_path)
    elif file_type == 'json':
        df = pd.read_json(file_path)
    elif file_type == 'xml':
        df = pd.read_xml(file_path)
    else:
        print("user enterd format is not supported.Plz try csv,excel,text,parquet,json,xml")
    return df
# df = read_file(file_path=r'C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Data\CSV_file\DIM_Customer_Source.csv',
#                file_type= 'csv',
#                user_sep = ',',
#                user_header=0)
#
# print(df)