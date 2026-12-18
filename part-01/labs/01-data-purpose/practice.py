from api import read_jsonl, RAW
rows, errors = read_jsonl(RAW)
row_index = 2
line, row = rows[row_index]
print("원본 줄:", line)
print("문의:", row["message"])
print("사람 분류:", row["category"])
print("같은 상황:", row["group_id"])
print("읽기 오류:", errors)
