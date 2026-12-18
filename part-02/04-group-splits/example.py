from api import prepare, split_by_group, describe_splits
clean, review = prepare()
seed = 42
splits = split_by_group(clean, seed=seed)
describe_splits(splits)
for name, rows in splits.items():
    print(name, sorted({row["group_id"] for row in rows}))
