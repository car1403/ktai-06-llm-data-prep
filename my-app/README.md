# 내가 만든 데이터 실행하기

[전체 목차](../README.md) · [분할 실습](../lessons/README.md#03-분할저장전달) · [파일 전달](../HANDOFF.md)

06 최상위 터미널에서 `python my-app/build_dataset.py`를 실행합니다. macOS는 `python3 my-app/build_dataset.py`입니다.

1. [build_dataset.py](build_dataset.py)의 `source`, `seed`, `output` 값을 읽고 제공 원본으로 먼저 실행합니다.
2. 검토 건 하나를 수정해 보려면 `data/raw-questions.jsonl`을 `data/my-questions.jsonl`로 복사합니다. 사본을 수정하고 코드의 source를 `ROOT / "data/my-questions.jsonl"`로 바꿉니다.
3. `outputs/my-app`을 열어 세 분할과 `review.jsonl`을 확인합니다. 바꾼 원본 줄, 검토 건수와 세 파일의 상황 ID를 기록합니다.
