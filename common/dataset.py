# 준비 코드: json은 JSON 한 줄 읽기·쓰기, random은 묶음 순서 섞기에 사용합니다.
import json
import random
import unicodedata
import os
from tempfile import NamedTemporaryFile
from collections import Counter, defaultdict
from pathlib import Path

# 준비 파일 위치에서 위로 올라가며 06 원본 데이터가 있는 폴더를 찾습니다.
# 각 랩의 준비 파일도 같은 원본을 읽고 06 최상위 outputs에 저장합니다.
# 이 탐색은 파일 배치를 위한 준비 처리이며 학생의 수정 대상이 아닙니다.
ROOT = None
for parent in Path(__file__).resolve().parents:
    if (parent / "build_dataset.py").is_file() and (parent / "data").is_dir():
        ROOT = parent
        break
if ROOT is None:
    raise SystemExit("06 전체 폴더를 열어 주세요. 랩 파일만 따로 복사하면 원본을 찾을 수 없습니다.")
RAW = ROOT / "data/raw-questions.jsonl"
OUTPUT = ROOT / "outputs"
LABELS = {"요금", "배송", "계정"}


def read_jsonl(path):
    """JSONL을 읽어 (줄 번호, 문의) 목록과 읽기 오류 목록을 반환합니다."""
    # 줄 번호를 남겨 잘못된 입력이 어디에서 왔는지 찾습니다.
    # 정상 JSON 객체는 줄 번호와 함께, 읽기 실패는 이유와 함께 모읍니다.
    records = []
    rejected = []
    try:
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError):
        raise SystemExit("원본 파일을 읽지 못했습니다. 파일 위치와 UTF-8 저장을 확인하세요.") from None
    for line_number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            rejected.append({"line": line_number, "reason": "JSON 문법 오류"})
            continue
        if not isinstance(row, dict):
            rejected.append({"line": line_number, "reason": "JSON 객체가 아님"})
            continue
        records.append((line_number, row))
    return records, rejected


def normalize(text):
    """문자 형태와 불필요한 공백만 정리하고 문의의 뜻은 유지합니다."""
    # 한글 조합을 맞추고 줄바꿈과 연속 공백을 한 칸으로 바꿉니다.
    normalized_text = unicodedata.normalize("NFC", text)  # 같은 한글을 같은 문자 형태로 맞춥니다.
    words = normalized_text.split()
    return " ".join(words)


def prepare(path=RAW):
    """원본을 바꾸지 않고 정상 문의 목록과 검토 이유 목록을 반환합니다."""
    records, rejected = read_jsonl(path)
    candidates = []
    # 먼저 ID별 등장 횟수를 세어 반복 ID의 모든 행을 검토할 수 있게 합니다.
    id_counts = Counter()
    for line_number, row in records:
        row_id = row.get("id")  # 키가 없으면 None입니다.
        if isinstance(row_id, str):  # 문자열일 때만 공백 정리를 적용합니다.
            normalized_id = normalize(row_id)
            id_counts[normalized_id] += 1
    for line, row in records:
        fields = ("id", "group_id", "category", "message")
        has_invalid_field = False
        for key in fields:
            value = row.get(key)
            if not isinstance(value, str):
                has_invalid_field = True
                break
            if normalize(value) == "":
                has_invalid_field = True
                break
        if has_invalid_field:
            rejected.append({"line": line, "reason": "필수 값 누락 또는 빈 값"})
            continue
        item = {}
        for key in fields:
            item[key] = normalize(row[key])
        if id_counts[item["id"]] > 1:
            rejected.append({"line": line, "reason": "문의 ID 중복"})
        elif item["category"] not in LABELS:
            rejected.append({"line": line, "reason": "허용되지 않은 분류"})
        else:
            candidates.append((line, item))

    labels_by_message = defaultdict(set)
    for _, item in candidates:
        labels_by_message[item["message"]].add(item["category"])

    cleaned = []
    seen = set()  # 중복 없이 이미 사용한 본문을 기록하는 집합입니다.
    for line, item in candidates:
        message = item["message"]
        if len(labels_by_message[message]) > 1:
            rejected.append({"line": line, "reason": "같은 문의의 분류 충돌"})
        elif message in seen:
            rejected.append({"line": line, "reason": "동일 본문 중복"})
        else:
            seen.add(message)
            cleaned.append(item)
    return cleaned, sorted(rejected, key=lambda item: item["line"])


def split_by_group(records, seed=42):
    """정상 문의를 받아 train·validation·test 목록의 딕셔너리를 반환합니다."""
    # 같은 사례에서 만든 여러 문장은 같은 묶음에 남깁니다.
    # prepare로 검사한 정상 행을 전달합니다. 원본을 바로 분할하지 않습니다.
    unique_groups = set()
    for row in records:
        unique_groups.add(row["group_id"])
    groups = sorted(unique_groups)
    if len(groups) < 3:
        raise ValueError("학습·검증·테스트를 만들려면 묶음이 세 개 이상 필요합니다.")
    random.Random(seed).shuffle(groups)
    # 묶음의 약 70%를 학습으로 쓰되 검증·테스트에 최소 한 묶음씩 남깁니다.
    train_end = min(max(1, int(len(groups) * 0.7)), len(groups) - 2)
    # 문장 수 비율이 아닌 묶음 수 기준입니다. 나머지는 테스트가 됩니다.
    validation_end = train_end + max(1, int(len(groups) * 0.15))
    group_sets = {
        "train": set(groups[:train_end]),
        "validation": set(groups[train_end:validation_end]),
        "test": set(groups[validation_end:]),
    }
    splits = {}
    for name, selected in group_sets.items():
        selected_rows = []
        for row in records:
            if row["group_id"] in selected:
                selected_rows.append(row)
        splits[name] = selected_rows
    return splits


def split_classroom_groups(records, seed=42):
    """수업용 분할입니다. 분류마다 같은 상황을 한 묶음으로 배정합니다."""
    label_by_group = {}
    groups_by_label = {label: set() for label in sorted(LABELS)}
    for row in records:
        group = row["group_id"]
        label = row["category"]
        previous = label_by_group.setdefault(group, label)
        if previous != label:
            raise ValueError(f"{group}의 문의에 서로 다른 분류가 있습니다. 원본을 검토하세요.")
        groups_by_label[label].add(group)

    randomizer = random.Random(seed)
    split_by_id = {}
    for label, group_ids in groups_by_label.items():
        if len(group_ids) < 3:
            raise ValueError(f"{label} 분류에 서로 다른 상황이 세 묶음 이상 필요합니다.")
        groups = sorted(group_ids)
        randomizer.shuffle(groups)
        # 분류별로 검증과 테스트에 한 묶음씩 남기고 나머지는 학습에 둡니다.
        split_by_id[groups[0]] = "validation"
        split_by_id[groups[1]] = "test"
        for group in groups[2:]:
            split_by_id[group] = "train"

    splits = {"train": [], "validation": [], "test": []}
    for row in records:
        splits[split_by_id[row["group_id"]]].append(row)
    return splits


def write_jsonl(path, records):
    """한 줄에 한 객체씩 저장합니다. 같은 이름의 파일은 덮어씁니다."""
    path = Path(path)
    temporary = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(mode="w",encoding="utf-8",newline="\n",dir=path.parent,delete=False) as file:
            temporary = Path(file.name)
            for row in records:
                file.write(json.dumps(row,ensure_ascii=False)+"\n")
        os.replace(temporary,path)
    except OSError:
        raise ValueError("저장 경로·권한·공간을 확인하세요. 최종 파일 검증을 다시 실행하세요.") from None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
