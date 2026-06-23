from abc import ABC, abstractmethod
from collections.abc import Awaitable


class Event: ...


class UserCreated(Event): ...


class Context: ...


class AdminContext(Context): ...


class Result: ...


class EventHandler(ABC):
    @abstractmethod
    def handle(self, event: Event, context: Context) -> Awaitable[Result]: ...


class BrokenHandler(EventHandler):
    async def handle(self, event: UserCreated, context: AdminContext) -> str:
        return "wrong parameter types and wrong return type"
