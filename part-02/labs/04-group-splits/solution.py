# 해설: train은 학습, validation은 설정 비교, test는 마지막 평가용입니다. 같은 상황을 말만 바꾼 문의는 같은 분할에 두어 평가 데이터가 학습에 섞이는 것을 줄입니다.
# 같은 group_id가 두 분할에 걸치지 않아야 합니다. seed 변경은 분할 원리를 보는 연습이며 test 성적에 맞춰 고르는 활동이 아닙니다.
from api import prepare, split_by_group, describe_splits
clean, review = prepare()
seed = 42
splits = split_by_group(clean, seed=seed)
describe_splits(splits)
for name, rows in splits.items():
    print(name, sorted({row["group_id"] for row in rows}))
