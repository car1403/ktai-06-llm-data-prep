# 랩 · 최종 파일 생성과 07·08 전달

[단원 설명](../../06-export-and-verify/README.md)

## 진행 순서

1. [practice.py](practice.py)를 실행하고 원본·출력 값을 대조합니다.
2. **원본 검토와 seed**를 바꿔 다시 확인합니다.
3. 원본에서 문제가 있는 한 행 또는 정상 행을 골라 이유를 설명합니다.
4. [review.md](review.md)에 바꾼 값·실제 결과·판정 이유를 기록합니다.

## 완료 기준

07에는 test.jsonl을, 08에는 train.jsonl·validation.jsonl·test.jsonl을 복사합니다. clean·review·manifest와 lab- 파일은 학습 입력으로 복사하지 않습니다.

정리·검토·분할을 한 번에 실행하고 실제 저장 파일을 다시 읽어 확인합니다. 파일 내용의 해시와 개수를 남겨 서로 다른 생성본이 섞였는지도 확인합니다.

## 답안과 비교

<details><summary>시도한 뒤 해설 답안 보기</summary>

[solution.py](solution.py)의 변수와 주석을 비교합니다. 정리 후 문장이 달라도 의미가 유지되는지, 같은 그룹이 함께 나뉘는지처럼 해당 기준을 확인하세요.

</details>

실제 모델 초안을 요청한 경우 모델명과 본인의 최종 판정을 구분합니다. 원본·정답을 자동 확정한 것으로 기록하지 않습니다.

[파일 전달 안내](../../../HANDOFF.md)
