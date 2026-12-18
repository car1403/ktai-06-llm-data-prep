# 해설: 07에서는 문의만 보내고 응답 뒤 category와 비교합니다. 08의 학습 예제는 문의와 정답을 함께 쓰지만 최종 평가 요청에는 정답을 넣지 않습니다.
# model_input에는 문의와 선택지만 있고 “이 문의의 정답은 요금” 같은 문장은 없어야 합니다.
from api import prepare
clean, review = prepare()
row_index = 0
row = clean[row_index]
model_input = "요금·배송·계정 중 하나로 분류하세요.\n문의: " + row["message"]
expected = row["category"]
print("모델에 보낼 입력:", model_input)
print("응답 뒤 비교할 정답:", expected)
