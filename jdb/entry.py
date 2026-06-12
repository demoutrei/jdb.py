from typing import Any


class Entry:
  def __init__(self) -> None:
    ...

  
  @property
  def data(self) -> dict[str, Any]:
    ...
  
  
  @property
  def name(self) -> str:
    ...