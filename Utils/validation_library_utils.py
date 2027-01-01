
def count_valiadtion(source,target):
    print("="*100)
    print("count validation has started")
    print("="*100)
    if len(source) == len(target):
        print(f"source count and target is matching! source count: {len(source)} and target count: {len(target)}")

    else:
        print(f"source count and target is NOT matching! source count: {len(source)} and target count{len(target)}")
    print("=" * 100)
    print("count validation has completed")
    print("=" * 100)

def duplicate(df,primerykey):
    print("=" * 100)
    print("Duplicate validation has started")
    print("=" * 100)
    duplicates = df.groupby(primerykey).size().reset_index(name='count').query('count>1')

    print("duplicates datafarme")
    if len(duplicates)>0:
        print("Duplicates is present .Below is sample primerykes")
        print(duplicates)
    else:
        print("No duplicates present")
    print("=" * 100)
    print("Duplicate validation has completed")
    print("=" * 100)

def null_check(df,null_columns):
    print("=" * 100)
    print("Null check validatioon has started")
    print("=" * 100)
    null_columns_list = str(null_columns).split(',')
    for col in null_columns_list:
        null_rows = df[df[col].isnull()]
        # print("null rows",null_rows)
    if null_rows.shape[0] > 0:
        print(f"{col} null rows present")
    else:
        print(f"{col} null rows not present")

    print("=" * 100)
    print("Null check validatioon has completed")
    print("="*100)






def data_compare(source, target):
    print("=" * 100)
    print("Data compare validation has started")
    print("=" * 100)

    # 1. Check if shapes match first (.compare requires identical dimensions and indices)
    if source.shape != target.shape:
        print(f"Data is mismatch! Shapes do not match: Source {source.shape} vs Target {target.shape}")
    elif not source.columns.equals(target.columns):
        print("Data is mismatch! Column names do not match.")
    else:
        # 2. Perform comparison
        diff = source.compare(target)

        # 3. An empty diff DataFrame means 0 differences were found
        if diff.empty:
            print("Result: Data is matched")
        else:
            print(f"Result: Data is mismatch ({len(diff)} mismatched row(s) found):")
            print(diff)

    print("=" * 100)
    print("Data comparison has completed")
    print("=" * 100)


def schema_check(source,target):
    print("="*100)
    print("schema validation has started")
    print("=" * 100)
    source_columns = set(source.columns)
    target_columns = set(target.columns)

    diff = source_columns.difference(target_columns)
    if len(diff)>0:
        print("schema is not matching")
        print(diff)
    else:
        print("schema is matching")
    print("=" * 100)
    print("schema validation has completed")
    print("=" * 100)