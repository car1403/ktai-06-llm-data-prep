from api import normalize, review_data
message = "  지난달보다   요금이 많이 나왔어요. "
print("정리 전:", repr(message))
print("정리 후:", normalize(message))
clean, review = review_data()
print("첫 정상 행:", clean[0])
