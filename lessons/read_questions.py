from common.dataset import RAW, read_jsonl


if __name__ == "__main__":
    rows, errors = read_jsonl(RAW)
    # 한 상황의 표현 두 건을 읽습니다. G-8은 배송지 변경입니다.
    group_id = "G-8"
    for _, row in rows:
        if row.get("group_id") == group_id:
            print("상황:", group_id, "문의:", row.get("message"), "정답:", row.get("category"))
    print("읽은 문의:", len(rows), "읽기 오류:", len(errors))
