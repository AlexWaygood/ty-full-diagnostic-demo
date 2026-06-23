from collections.abc import Mapping
from typing import Literal, Protocol, TypeVar, overload


@overload
def render(
    value: int,
    *,
    width: int = 80,
    color: Literal["auto", "always", "never"] = "auto",
) -> str: ...


@overload
def render(
    value: bytes,
    *,
    encoding: str,
    errors: Literal["strict", "ignore", "replace"] = "strict",
) -> str: ...


@overload
def render(
    value: Mapping[str, int],
    *,
    sort_keys: bool,
) -> list[str]: ...


def render(value: object, **options: object) -> object:
    return value, options


class Encoder(Protocol):
    @property
    def name(self) -> str: ...

    def encode(
        self,
        payload: Mapping[str, object],
        *,
        pretty: bool,
    ) -> bytes: ...


Text = TypeVar("Text", str, bytes)


def join_fragments(left: Text, right: Text, separator: Text) -> Text:
    return left + separator + right
