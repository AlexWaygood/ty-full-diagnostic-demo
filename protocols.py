from collections.abc import Mapping

from library import Encoder


class CheerfullyBrokenEncoder:
    name = 404

    def encode(
        self,
        payload: list[str],
        *,
        pretty: str,
    ) -> str:
        return "absolutely not bytes"


encoder: Encoder = CheerfullyBrokenEncoder()


def send(encoder: Encoder, payload: Mapping[str, object]) -> bytes:
    return encoder.encode(payload, pretty=True)


send(CheerfullyBrokenEncoder(), {"answer": 42})
