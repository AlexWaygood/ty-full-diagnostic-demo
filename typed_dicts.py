from typing import Literal, TypedDict


class Deployment(TypedDict):
    name: str
    replicas: int
    environment: dict[str, str]
    strategy: Literal["rolling", "blue-green"]


deployment: Deployment = {
    "name": 9001,
    "replicas": "an enthusiastic multitude",
    "environment": {
        "LOG_LEVEL": 20,
        "FEATURE_FLAG": False,
    },
    "strategy": "release everything everywhere all at once",
}
