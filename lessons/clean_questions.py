from common.dataset import RAW, normalize, prepare, read_jsonl


if __name__ == "__main__":
    message = "  배송   주소를 바꾸고 싶어요.  "
    print("정리 전:", repr(message))
    print("정리 후:", repr(normalize(message)))

    clean, review = prepare(RAW)
    source_rows, _ = read_jsonl(RAW)
    rows_by_line = dict(source_rows)
    print("정상:", len(clean), "검토:", len(review))
    for item in review:
        line = item["line"]
        row = rows_by_line.get(line, {})
        print(line, "줄", item["reason"], repr(row.get("message")), row.get("category"))
