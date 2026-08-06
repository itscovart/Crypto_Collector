from pathlib import Path


def get_query(filename: str):
    path = Path(__file__).parent.parent / "database" / filename

    return path.read_text(encoding="utf-8")
