import os

TEXT = """OfficeComes moves your whole office to wherever you woke up, so your commute is already done. One tap relocates your desk, team, and boss's meeting room to your street for the morning.
- Full office relocation before 9 a.m.
- Desk, badge reader, and coffee machine included
- Everyone else commutes to you instead
Download OfficeComes and be first in, without leaving home."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
