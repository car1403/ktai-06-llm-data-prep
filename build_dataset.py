# 준비된 데이터 검사·분할·저장 함수를 가져옵니다.
from common.course import build

# 이 파일을 직접 실행할 때만 아래 처리를 시작합니다.
if __name__ == "__main__":
    build(seed=42, balanced=True)
    print("outputs에 저장했습니다. 모델을 학습한 것은 아닙니다.")
