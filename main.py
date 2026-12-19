import os

TEXT = """BlameDerek moves your late arrival onto Derek's badge before your boss checks the door log. Pick a coworker, shift your 9:04 tap to his record, and send your boss the apology draft already signed by Derek.
- Badge-time transfer in one tap
- Door-log receipt with Derek arriving twice
- HR warning addressed to Derek, not you
Download BlameDerek and let Derek be late for both of you."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
