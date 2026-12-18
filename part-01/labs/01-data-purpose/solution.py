# 해설: 05의 문단은 답변 근거입니다. 06의 한 행은 모델에 보낼 문의와 비교할 분류입니다. 같은 텍스트라도 쓰는 목적과 저장 항목이 다릅니다.
# 첫 행은 요금 문의이며 category는 요금입니다. 다른 row_index로 배송·계정 문의도 읽어 보세요.
from api import read_jsonl, RAW
rows, errors = read_jsonl(RAW)
row_index = 0
line, row = rows[row_index]
print("원본 줄:", line)
print("문의:", row["message"])
print("사람 분류:", row["category"])
print("같은 상황:", row["group_id"])
print("읽기 오류:", errors)
