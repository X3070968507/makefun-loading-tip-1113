"""Write one funny loading-screen tip for real life to /output/entry.txt."""

import os

TIP = (
    "Loading tip: Adulting has no tutorial; press buttons confidently, "
    "nod at error messages, and pretend this was the plan."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
