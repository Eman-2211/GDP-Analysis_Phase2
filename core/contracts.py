#core - handling input/output plugins 

from typing import Protocol, List, Any, runtime_checkable

@runtime_checkable
class DataSink(Protocol):
    def write(self, data: dict) -> None:
        ...


class PipelineService(Protocol):
    def execute(self, raw_data: List[Any]) -> None:
        ...