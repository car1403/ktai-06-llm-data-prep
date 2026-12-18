import sys
from pathlib import Path

# 06의 읽기·검증 함수를 사용할 수 있도록 과정 최상위 폴더를 지정합니다.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from common.course import build
from common.dataset import RAW, OUTPUT


if __name__ == "__main__":
    # 제공 원본으로 먼저 실행한 뒤 자신의 원본 사본 경로를 넣어 봅니다.
    source = RAW
    seed = 42
    output = OUTPUT / "my-app"
    # 원본 읽기 → 정리 → 상황별 분할 → 저장 → 저장 파일 검증 순서입니다.
    build(seed=seed, source=source, output=output, balanced=True)
    print("전달 파일 위치:", output)
