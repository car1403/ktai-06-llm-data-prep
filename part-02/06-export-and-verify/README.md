# 최종 파일 생성과 07·08 전달 · 2시간

[파트 목차](../README.md) · [연결 랩](../labs/06-export-and-verify/README.md)

## 왜 배우나요?

정리·검토·분할을 한 번에 실행하고 실제 저장 파일을 다시 읽어 확인합니다. 파일 내용의 해시와 개수를 남겨 서로 다른 생성본이 섞였는지도 확인합니다.

01~05에서 배운 문자열·모델 연결·사람 판정은 재사용하고, 이번에는 문의 데이터가 준비되는 과정을 확인합니다.

## 실행 전 준비

06 교과 전체를 열고 [SETUP](../../SETUP.md)에서 Python 환경을 준비합니다. data/raw-questions.jsonl은 가상 원본입니다. 원본을 보존한 채 예제 변수부터 바꿉니다. DB·임베딩·API 서버는 새로 실행하지 않습니다.

## 코드 흐름

[example.py](example.py)를 열어 읽습니다.

1. build는 기존 검사·그룹 분할 기능을 사용하고 outputs에 다섯 JSONL을 만듭니다.
2. manifest.jsonl은 생성 원본·파일 해시·건수의 확인 기록입니다. 다음 교과 학습 파일과 구분합니다.
3. verify_export가 원본 변경·파일 손상·분할 겹침을 검사한 뒤 전달 안내를 출력합니다.

직접 바꿔 볼 값은 **원본 검토와 seed**입니다. 파일 검사·분할·저장은 common의 준비 기능을 사용합니다.

## 실행하고 확인하기

06 .venv로 ▶ Run Python File in Terminal을 실행합니다. 모델 연결은 3번의 use_llm=True일 때만 발생합니다. 나머지 데이터 준비는 로컬 파일 처리입니다.

07에는 test.jsonl을, 08에는 train.jsonl·validation.jsonl·test.jsonl을 복사합니다. clean·review·manifest와 lab- 파일은 학습 입력으로 복사하지 않습니다.

## 오류·주의점

파일이 없으면 교과 전체 폴더와 data 위치를 확인합니다. JSON 오류는 원본 줄 번호로 찾습니다. test를 보고 유리한 라벨이나 seed로 바꾸지 않고 검토 이유를 기록합니다. 이 작은 자료의 분포는 실습용이며 실제 서비스 대표성을 보장하지 않습니다.

[연결 랩](../labs/06-export-and-verify/README.md)에서 값·입력을 바꿔 같은 원칙이 유지되는지 확인하세요.
