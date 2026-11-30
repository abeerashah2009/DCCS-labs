"""Output formatters - polymorphism through an abstract base class."""

from __future__ import annotations

import json
from abc import ABC, abstractmethod
from collections.abc import Mapping


class Reporter(ABC):
    """Turn a mapping of results into a printable string."""

    name: str = "base"

    @abstractmethod
    def render(self, data: Mapping[str, object]) -> str:
        """Return the formatted report."""


class TextReporter(Reporter):
    name = "text"

    def render(self, data: Mapping[str, object]) -> str:
        lines: list[str] = []
        for key, value in data.items():
            if isinstance(value, Mapping):
                lines.append(f"{key}:")
                lines.extend(f"  {k!s:<16} {v}" for k, v in value.items())
            elif isinstance(value, list):
                lines.append(f"{key}:")
                lines.extend(f"  {item!s:<16} {count}" for item, count in value)
            elif isinstance(value, float):
                lines.append(f"{key:<18} {value:.2%}")
            else:
                lines.append(f"{key:<18} {value}")
        return "\n".join(lines)


class JsonReporter(Reporter):
    name = "json"

    def render(self, data: Mapping[str, object]) -> str:
        return json.dumps(data, indent=2)


REPORTERS: dict[str, type[Reporter]] = {
    cls.name: cls for cls in (TextReporter, JsonReporter)
}


def get_reporter(name: str) -> Reporter:
    """Factory: look up a reporter class by name and instantiate it."""
    try:
        return REPORTERS[name]()
    except KeyError:
        raise ValueError(
            f"unknown format {name!r}; use one of {sorted(REPORTERS)}"
        ) from None
