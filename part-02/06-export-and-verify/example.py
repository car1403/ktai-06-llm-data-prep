from api import build, verify_export
seed = 42
build(seed=seed)
splits = verify_export()
print("07로 복사할 test:", len(splits["test"]))
print("08로 복사할 train·validation·test가 준비됐습니다.")
