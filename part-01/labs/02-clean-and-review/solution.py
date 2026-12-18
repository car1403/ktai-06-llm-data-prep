# 해설: 공백·문자 형태를 정리하되 문의 의미는 유지합니다. 빈 값·분류 오타·동일 본문·분류 충돌은 원본 줄과 이유를 남겨 사람이 검토합니다.
# 검토 사유에는 빈 값·허용되지 않은 분류·동일 본문·분류 충돌이 나옵니다. 원본 파일은 자동 수정하지 않습니다.
from api import normalize, review_data
message = "  지난달보다   요금이 많이 나왔어요. "
print("정리 전:", repr(message))
print("정리 후:", normalize(message))
clean, review = review_data()
print("첫 정상 행:", clean[0])
