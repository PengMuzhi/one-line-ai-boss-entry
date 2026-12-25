import os

LINE = "I verify before I bill, ship what I tested, and flag the risk before it becomes your outage - hire me and your roadmap stops being a rumor."

def main():
    assert "\n" not in LINE and len(LINE) <= 200, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"chars={len(LINE)} path={path}")

if __name__ == "__main__":
    main()
