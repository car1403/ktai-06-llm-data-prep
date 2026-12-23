# 06 · 문의 분류 데이터 준비

**본수업 1시간.** 가상의 문의와 사람이 붙인 분류를 읽고, 같은 상황끼리 묶어 학습·검증·테스트 파일을 만듭니다. 05에서 검색했던 “배송 주소를 바꾸고 싶어요”는 여기서 입력 문장이고, **배송**은 그 문의의 정답입니다. [실행 준비](SETUP.md)

| 순서 | 시간 | 수업에서 볼 결과 |
|---|---:|---|
| [Part 01 · 원본 읽기와 검토](part-01/README.md) | 25분 | 같은 상황의 문의 두 건, 정상·검토 건수와 이유 |
| [Part 02 · 분할과 전달](part-02/README.md) | 35분 | 학습·검증·테스트 파일과 전달 검증 결과 |

## 바로 실행

06 최상위 터미널에서 아래 세 명령을 실행합니다. macOS에서는 `python3`를 사용합니다.

```powershell
python -m lessons.read_questions
python -m lessons.clean_questions
python my-app/build_dataset.py
```

- **읽기**에서 배송지 변경 문의 두 건의 `group_id`가 모두 `G-8`인지 확인합니다.
- **정리**에서 정상 18건·검토 6건과 검토 이유를 확인합니다. 이 수치는 제공 원본 기준입니다. [상황별 문의와 오류 예시](data/README.md)
- **분할**에서 `전달 파일 검증 통과`를 확인합니다. `outputs/my-app`의 학습·검증·테스트는 기본 원본 기준 각 6건입니다. 같은 상황의 문의는 한 파일에 들어갑니다.

## 다음 과정에 전달

07은 `test.jsonl`, 08은 `train.jsonl`·`validation.jsonl`·`test.jsonl`을 사용합니다. [복사 경로와 파일 역할](HANDOFF.md)

원본 사본 수정, seed 비교, 별도 분할 프로그램 실행은 시간이 남을 때 합니다. [따라 하기](lessons/README.md) · [선택 복습](CHALLENGES.md)
