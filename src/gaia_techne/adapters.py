"""Model adapters: what stands where the generator stands.

The architecture is model-agnostic. A local LLM, a statistical model or a
human typist can produce the text; what the architecture fixes is what any
produced text may count as. An adapter has one duty only:
`generate(task, premises)` returns text, nothing else. Whether the text is a
claim, what reach it has and whether it may be used is decided by the canon
and by others, never by the adapter.

A plain function `(task, premises) -> str` is accepted and wrapped.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, List, Protocol, runtime_checkable

from .ethos.premises import Premise


@runtime_checkable
class GeneratorAdapter(Protocol):
    name: str

    def generate(self, task: str, premises: List[Premise]) -> str: ...


@dataclass
class FunctionAdapter:
    """Wraps a function as an adapter."""

    fn: Callable[[str, List[Premise]], str]
    name: str = "model"

    def generate(self, task: str, premises: List[Premise]) -> str:
        return self.fn(task, premises)


def as_adapter(generator: Any, name: str = "model") -> GeneratorAdapter:
    if isinstance(generator, GeneratorAdapter):
        return generator
    if callable(generator):
        return FunctionAdapter(generator, name=name)
    raise TypeError("a generator is a function (task, premises) -> str or an object with generate()")

