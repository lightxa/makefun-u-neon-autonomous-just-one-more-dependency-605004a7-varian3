"""Just One More Dependency: one-line excuse entry."""

from pathlib import Path

ENTRY = (
    "Just one more: a package that returns true. "
    "If I write `return true` myself, I become the unmaintained "
    "dependency nobody dares remove."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
