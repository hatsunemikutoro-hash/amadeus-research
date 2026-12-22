from pathlib import Path

def get_path(*paths) -> Path:
    root = Path(__file__).resolve().parents[2]
    return root.joinpath(*paths)
