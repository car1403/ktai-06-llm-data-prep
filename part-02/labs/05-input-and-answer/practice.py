from api import prepare
clean, review = prepare()
row_index = 2
row = clean[row_index]
model_input = "요금·배송·계정 중 하나로 분류하세요.\n문의: " + row["message"]
expected = row["category"]
print("모델에 보낼 입력:", model_input)
print("응답 뒤 비교할 정답:", expected)
