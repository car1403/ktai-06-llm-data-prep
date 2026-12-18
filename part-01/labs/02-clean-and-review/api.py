# 01~05처럼 교과 전체 폴더에서 공통 준비 기능을 사용합니다.
import sys
from pathlib import Path
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "build_dataset.py").is_file())
sys.path.insert(0,str(ROOT))
from common.dataset import read_jsonl, RAW, normalize, prepare, split_by_group
from common.course import preview_raw, review_data, label_draft, describe_splits, build, verify_export
