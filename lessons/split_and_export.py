from common.course import build
from common.dataset import OUTPUT


if __name__ == "__main__":
    # 같은 숫자로 다시 실행하면 같은 상황이 같은 분할에 배정됩니다.
    seed = 42
    splits = build(seed=seed, output=OUTPUT / "lesson-03", balanced=True)
    for name, rows in splits.items():
        groups = sorted({row["group_id"] for row in rows})
        print(name, "상황 ID:", groups)
