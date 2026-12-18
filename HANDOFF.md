# 07·08에 파일 전달하기

[목차](README.md) · [최종 실행](my-app/README.md)

06 최상위에서 `python my-app/build_dataset.py`를 실행합니다. 동일한 원본과 seed로 실행하면 같은 분할이 나옵니다. **전달 파일 검증 통과**를 확인하고 `outputs/my-app`에서 같은 실행으로 생성한 파일을 복사합니다.

| 파일 | 용도 | 전달 위치 |
|---|---|---|
| `train.jsonl` | 모델 학습 | 08의 `data/from-06` |
| `validation.jsonl` | 학습 중 확인 | 08의 `data/from-06` |
| `test.jsonl` | 학습 전 확인과 최종 비교 | 07·08의 `data/from-06` |
| `clean.jsonl`, `review.jsonl`, `manifest.jsonl` | 정리 결과·검토 이유·생성 기록 | 06에 보관 |

각 문의는 `id`, `group_id`, `message`, `category`를 담습니다. 제공 원본 기준으로 각 분할은 6건이며 요금·배송·계정이 각각 2건씩 들어갑니다. 동일한 ID·본문·상황 묶음은 서로 다른 파일에 겹치지 않습니다. 이 작은 자료는 학습과 전달 절차 실습에 사용합니다.

생성 뒤 문의나 분류를 수정할 때는 원본 사본을 고치고 다시 생성한 뒤 같은 실행의 파일 세 개를 사용합니다.
