from ._database import Database
from pathlib import Path
from typing import IO


def load(path: str) -> None:
  if not isinstance(path, str):
    raise TypeError(f"path: Must be an instance of {str}; not {path.__class__}")
  path: str = path.strip()
  if not path:
    raise ValueError("path: Must not be an empty string")
  return Database(Path(path))