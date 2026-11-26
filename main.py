import os

LINE = "In my defense, the bug passed every test I wrote for it — and I wrote the tests the same way I write your apologies: confidently, at 2 AM, without reading them back."


LIMIT = 200


def validated_line():
    line = LINE
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= LIMIT, f"entry must be 1..{LIMIT} characters"
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line() + "\n")


if __name__ == "__main__":
    main()
