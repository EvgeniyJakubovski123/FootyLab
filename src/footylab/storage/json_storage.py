import json
from pathlib import Path
from typing import Any, Generic, Protocol, Self, TypeVar


class Serializable(Protocol):
    def to_dict(self) -> dict[str, Any]: ...

    @classmethod
    def get_from_dict(cls, data: dict[str, Any]) -> Self: ...


T = TypeVar("T", bound=Serializable)


class JsonStorage(Generic[T]):
    def __init__(self, file_path: str | Path, model_class: type[T]):
        self.file_path = Path(file_path)
        self.model_class = model_class

    def save(self, objects: list[T]) -> None:
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        data = [obj.to_dict() for obj in objects]

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self) -> list[T]:
        if not self.file_path.exists():
            return []

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return [self.model_class.get_from_dict(item) for item in data]
