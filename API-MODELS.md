# 선택 모델 검토

[목차](README.md)

선택 예제인 [분류 검토 프로그램](part-01/03-label-review/example.py)에서 `use_llm = True`로 바꾸면 실제 분류 초안을 한 건 요청합니다. 06 폴더에서 `python -m pip install -r requirements.txt`로 필요한 패키지를 준비하고, `.env.example`을 `.env`로 복사해 사용할 제공사의 키·모델 ID·포트를 설정합니다. macOS에서는 `python3`를 사용합니다.

06 터미널에서 `python part-01/03-label-review/example.py`로 실행합니다. `provider`에는 연결한 openai·gemini·qwen·kt 중 하나를 입력합니다. 출력된 초안과 자신의 분류 결과를 비교합니다.
