# 해설: 03에서 답변을 근거로 평가했듯 문의의 실제 목적과 라벨이 맞는지 읽습니다. LLM은 분류 초안을 제안할 수 있지만 원본의 정답을 자동으로 확정하지 않습니다.
# 상태만으로 요금·배송·계정을 확정하기 어렵습니다. 보류는 검토 상태이며 학습용 category의 네 번째 값이 아닙니다.
from api import label_draft
message = "상태를 확인하고 싶어요."
manual_label = "보류"  # 요금·배송·계정 중 판단할 정보가 충분한지 직접 읽습니다.
print("문의:", message, "사람 판정:", manual_label)
use_llm = False  # 필요할 때 True. 그때 실제 모델 요청 한 건입니다.
if use_llm:
    result = label_draft(message, provider="openai")
    print("원본 수정 전 사람이 다시 확인:", result)
