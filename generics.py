from collections.abc import Callable

from library import join_fragments


# A constrained TypeVar cannot simultaneously choose str and bytes.
join_fragments("hello", b"world", " / ")


class Request: ...


class AuthenticatedRequest(Request): ...


class Context: ...


class Response: ...


def install_handler(handler: Callable[[Request, Context], Response]) -> None: ...


def narrow_handler(request: AuthenticatedRequest, context: Context) -> bytes:
    return b"not a Response"


install_handler(narrow_handler)
