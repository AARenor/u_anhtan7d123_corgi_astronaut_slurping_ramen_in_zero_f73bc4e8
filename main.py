import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.abspath(__file__))
OUTPUT_ROOT = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
ASSET = os.path.join(ROOT, "corgi-astronaut.png")
OUTPUT_FILE = os.path.join(OUTPUT_ROOT, "entry.png")


def main():
    os.makedirs(OUTPUT_ROOT, exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT_FILE)


if __name__ == "__main__":
    main()
