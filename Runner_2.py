import pandas as pd
from Utils.read_file_utils import read_file
from Utils.validation_library_utils import (
    count_valiadtion,
    duplicate,
    data_compare,
    null_check,
    schema_check,
)

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

test_cases = pd.read_excel(
    r"C:\Users\Shree\PycharmProjects\ETL\ETL_Automation_Project\Configs\test_cases.xlsx",
    sheet_name="Sheet1",
).query("execution_ind == 'Y'")

validation_map = {
    "count_valiadtion": lambda src, tgt, r: count_valiadtion(source=src, target=tgt),
    "duplicate": lambda src, tgt, r: duplicate(df=tgt, primerykey=r["primery_key"]),
    "null_check": lambda src, tgt, r: null_check(df=tgt, null_columns=r["null_columns"]),
    "data_compare": lambda src, tgt, r: data_compare(source=src, target=tgt),
    "schema_check": lambda src, tgt, r: schema_check(source=src, target=tgt),
}

print(f"Total test cases to execute: {len(test_cases)}")

for run_no, (excel_idx, row) in enumerate(test_cases.iterrows(), start=1):
    print("\n" + "#" * 100)
    print(f"Running Test Case #{run_no} (Excel row index: {excel_idx})")
    print("#" * 100)

    try:
        source = read_file(
            file_path=row["source_path"],
            file_type=row["source_type"],
            user_sep=row["user_sep"],
            user_header=row["user_header"],
        )
        target = read_file(
            file_path=row["target_path"],
            file_type=row["target_type"],
            user_sep=row["user_sep"],
            user_header=row["user_header"],
        )

        selected_validations = [
            v.strip() for v in str(row["validation"]).split(",") if v.strip()
        ]

        for val_name in selected_validations:
            func = validation_map.get(val_name)
            if func:
                func(source, target, row)
            else:
                print(f"Warning: Unknown validation '{val_name}' skipped.")

        print(f"Test Case #{run_no} completed.")

    except Exception as e:
        print(f"ERROR in Test Case #{run_no} (Excel index {excel_idx}): {e}")