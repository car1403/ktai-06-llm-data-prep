from api import label_draft
message = "상태를 확인하고 싶어요."
manual_label = "보류"  # 요금·배송·계정 중 판단할 정보가 충분한지 직접 읽습니다.
print("문의:", message, "사람 판정:", manual_label)
use_llm = False  # 필요할 때 True. 그때 실제 모델 요청 한 건입니다.
if use_llm:
    result = label_draft(message, provider="openai")
    print("원본 수정 전 사람이 다시 확인:", result)
