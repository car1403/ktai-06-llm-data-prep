# 06 · Python 실행 실습

[전체 목차](../README.md) · [자료와 상황별 예시](../data/README.md) · [실행 준비](../SETUP.md)

명령은 06 최상위 터미널에서 실행합니다. Windows는 `python`, macOS는 `python3`를 사용합니다.

## 01 문의와 정답 읽기

30분 실습입니다.

```powershell
python -m lessons.read_questions
```

[read_questions.py](read_questions.py)는 배송지 변경 문의 두 건을 보여 줍니다. `message`는 모델에게 줄 문장, `category`는 사람의 분류, `group_id`는 같은 상황의 ID입니다. JSONL 파일은 한 줄에 한 문의를 담습니다.

코드의 `group_id`를 `G-4`와 `G-6`으로 바꿔 할인 누락과 재설정 메일 문의를 각각 실행합니다. 표현이 달라도 같은 상황인지 읽어 봅니다.

## 02 정리와 분류 검토

60분 실습입니다.

```powershell
python -m lessons.clean_questions
```

[clean_questions.py](clean_questions.py)는 글자 양쪽과 연속 공백을 정리해 보여 주고, 원본 줄 번호와 검토 이유를 출력합니다. 원본 실습 데이터에서는 정상 18건과 검토 6건이 나옵니다.

1. 공백 문의, `요굼` 오타, 중복 본문, 분류가 충돌하는 문장을 차례로 찾아봅니다.
2. “배송비가 청구서에 두 번 나왔어요”와 “앱에서 주소가 안 바뀌어요”를 읽습니다. 첫 문의에서 고객의 주된 목적은 무엇인가요? 두 번째 문의는 배송지인지 계정 주소인지 확인할 질문을 적습니다.
3. 원본 사본에서 오타 한 건을 수정해 보려면 검토 이유와 바꾼 분류를 메모하고 [my-app](../my-app/README.md)의 source로 사본을 선택합니다.

## 03 분할·저장·전달

90분 실습입니다.

```powershell
python -m lessons.split_and_export
python my-app/build_dataset.py
```

[split_and_export.py](split_and_export.py)는 학습·검증·테스트를 만들어 `outputs/lesson-03`에 저장합니다. 같은 상황의 두 문의는 같은 파일에 들어갑니다. 화면에 출력된 세 파일의 상황 ID를 비교해 겹치지 않는지 확인합니다.

[my-app](../my-app/README.md)에서는 원본·결과 경로와 `seed`를 확인하고 전체 흐름을 다시 실행합니다. 같은 seed로 한 번 더 실행해 같은 분할이 나오는지 확인합니다. 기본 원본의 세 분할에는 요금·배송·계정이 각각 두 건씩 들어갑니다. [07·08 전달 순서](../HANDOFF.md)
