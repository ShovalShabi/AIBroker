from __future__ import annotations

import os
from typing import Any


class SettingsConfigDict(dict):
    pass


class BaseSettings:
    def __init__(self, **kwargs: Any):
        annotations = getattr(self.__class__, "__annotations__", {})
        for field in annotations:
            if field in kwargs:
                value = kwargs[field]
            elif field in os.environ:
                raw = os.environ[field]
                value = raw.lower() == "true" if raw.lower() in {"true", "false"} else raw
            else:
                value = getattr(self.__class__, field)
            setattr(self, field, value)
