import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))
    except OSError:
        shutil.copyfile(SOURCE, "entry.png")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
