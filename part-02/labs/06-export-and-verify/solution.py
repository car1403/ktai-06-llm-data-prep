# 해설: 정리·검토·분할을 한 번에 실행하고 실제 저장 파일을 다시 읽어 확인합니다. 파일 내용의 해시와 개수를 남겨 서로 다른 생성본이 섞였는지도 확인합니다.
# 07에는 test.jsonl을, 08에는 train.jsonl·validation.jsonl·test.jsonl을 복사합니다. clean·review·manifest와 lab- 파일은 학습 입력으로 복사하지 않습니다.
from api import build, verify_export
seed = 42
build(seed=seed)
splits = verify_export()
print("07로 복사할 test:", len(splits["test"]))
print("08로 복사할 train·validation·test가 준비됐습니다.")
