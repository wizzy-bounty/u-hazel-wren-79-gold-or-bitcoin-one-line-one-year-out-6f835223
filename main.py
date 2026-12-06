import os

ENTRY = "Gold: it pays nothing, but central-bank demand cushions its falls, while Bitcoin can sit 40% down on the exact day you need it."


def main():
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
