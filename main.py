import os

LINE = (
    "Humans earn more by 2027: an agent can pass the surgeon's exam and "
    "the pilot's checkride, but no board will license software \u2014 and "
    "the license, not the knowledge, is what gets paid."
)


def main():
    # Gate self-check: the scorer accepts 1-280 characters, not only
    # whitespace. Fail loudly here rather than ship an invalid line.
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        raise ValueError("entry line outside the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
