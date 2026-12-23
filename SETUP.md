# 06 실행 위치와 준비

[수업 실행 명령](README.md#바로-실행) · [전달 위치](HANDOFF.md)

## 수업 전 한 번 준비

VS Code에서 `ktai-06-llm-data-prep` 전체 폴더를 엽니다. 터미널에서 `README.md`, `lessons`, `my-app`, `data`가 보이는 위치에서 실행합니다. 기본 과정에는 Python 표준 라이브러리를 사용합니다.

```powershell
python --version
Test-Path data/raw-questions.jsonl
```

macOS에서는 `python3 --version`, `ls data/raw-questions.jsonl`로 확인합니다. 제공 원본은 UTF-8 JSONL이며 한 줄에 문의 하나가 들어 있습니다. [원본과 예시](data/README.md)

## 수업 당일 확인

README의 명령 세 줄을 실행합니다. 읽기·정리 명령은 터미널에 결과를 출력하고, `my-app/build_dataset.py`가 `outputs/my-app`에 전달 파일을 씁니다. `전달 파일 검증 통과`를 본 다음 [복사 안내](HANDOFF.md)를 따릅니다.

| 증상 | 먼저 확인할 것 |
|---|---|
| python을 찾을 수 없음 | 앞 과정에서 설치한 Python이 실행되는 터미널인지 확인 |
| No module named lessons | 터미널이 06 최상위에 있는지 확인 |
| 문의 읽기 오류 | 파일의 UTF-8 저장 형식과 해당 줄의 JSON 문법 확인 |
| 정상·검토 건수 차이 | 제공 원본을 사용했는지, 원본 사본을 수정했는지 확인 |
| 생성 파일이 보이지 않음 | 최종 명령 실행 여부와 `outputs/my-app` 경로 확인 |

LLM으로 분류 초안을 만드는 선택 활동에만 모델 환경과 키를 준비합니다. [선택 모델 연결](API-MODELS.md)
