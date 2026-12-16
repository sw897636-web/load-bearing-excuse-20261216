"""Write the one-line load-bearing excuse entry.

The whole entry is a single sentence: a temporary sleep that quietly
became the only rate limiter three services and a billing cron share,
so deleting it is not a cleanup but an outage with paperwork.
"""

import os

LINE = (
    "The temporary sleep(0.5) is now our only rate limiter: three "
    "services and the billing cron pace themselves off it, so deleting "
    "it is a thundering herd with a commit message."
)


def main():
    # Gate guard: the sealed scorer accepts 1-200 UTF-8 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
