# import pandas as pd
#
# def extract_columns_from_mapping_doc(table_name):
#     df = pd.read_excel("../Data/Mapping_Document.xlsx",sheet_name=table_name)
#     return df["Target Column"].tolist()
#



###################################################################
import pandas as pd
import os


def extract_columns_from_mapping_doc(table_name):
    # 1. Get the absolute path of the directory where file_utils.py is (Utils folder)
    utils_dir = os.path.dirname(os.path.abspath(__file__))

    # 2. Go up one level to the root, then down into the Data folder
    file_path = os.path.join(utils_dir, "..", "Data", "Mapping_Document","Mapping_Document.xlsx")

    # 3. Read the excel using the full path
    df = pd.read_excel(file_path, sheet_name=table_name)
    return df["Target Column"].tolist()