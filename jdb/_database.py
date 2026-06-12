from . import __version__
from .entry import Entry
from .exceptions import InvalidHeaderError
from pathlib import Path
from typing import Optional, Self


class Database:
  def __init__(self, path: Path) -> None:
    if not isinstance(path, Path):
      raise TypeError(f"path: Must be an instance of {Path}; not {path.__class__}")
    self.__path: Path = path
    self._setup()
    self._validate()
  
  
  def __iter__(self) -> Self:
    return self


  def __next__(self) -> Entry:
    byte_data = self._read()
    print(f"{byte_data = }")
    if not byte_data:
      raise StopIteration


  def _read(self, byte_count: int = 1, *, offset: Optional[int] = None) -> bytes:
    if not isinstance(byte_count, int):
      raise TypeError(f"byte_count: Must be an instance of {int}; not {byte_count.__class__}")
    if byte_count < 1:
      raise ValueError("byte_count: Must be greater than or equal to 1")
    if offset is not None:
      if not isinstance(offset, int):
        raise TypeError(f"offset: Must be an instance of {int}; not {offset.__class__}")
      if offset < 0:
        raise ValueError("offset: Must be greater than or equal to 0")
    else:
      offset: int = 6 + self.index_offset
    with open(self.path, "rb") as file:
      file.seek(offset)
      return file.read(byte_count)


  def _setup(self) -> None:
    if not self.path.exists():
      self.path.touch()
      self.path.write_bytes(b"%b%b" % ("JDBA2".encode("utf-8"), b"\x00"))


  def _validate(self) -> None:
    if not self.path.is_file():
      raise ValueError("path: Must point to a valid file")
    if self.path.suffix != ".jdb":
      raise ValueError("path: File extension must end in '.jdb'")
    if self.magic != "JDBA2":
      raise InvalidHeaderError("Invalid 'magic' field")
      exit()
    if self.index_offset != int.from_bytes(b"\x00"):
      raise InvalidHeaderError("Invalid 'index_offset' field")
      exit()


  def drop(self) -> None:
    self.path.unlink()


  @property
  def index_offset(self) -> int:
    return int.from_bytes(self._read(4, offset = int.from_bytes(b"\x05")))


  @property
  def magic(self) -> str:
    return self._read(5, offset = 0).decode("utf-8")


  @property
  def path(self) -> Path:
    return self.__path