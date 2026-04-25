from __future__ import annotations

from typing import Any


class BaseModel:
    def __init__(self, **data: Any):
        for k, v in data.items():
            setattr(self, k, v)

    @classmethod
    def model_validate(cls, data: dict) -> "BaseModel":
        return cls(**data)

    def model_dump(self) -> dict:
        return self.__dict__.copy()


def Field(default: Any = None, **kwargs: Any) -> Any:
    if "default_factory" in kwargs and default is None:
        return kwargs["default_factory"]()
    return default
