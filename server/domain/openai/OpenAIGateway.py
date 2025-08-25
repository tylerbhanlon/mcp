from typing import Protocol, runtime_checkable

@runtime_checkable
class OpenAIGateway(Protocol):
    def get_response(self, input: str) -> str:
        ...