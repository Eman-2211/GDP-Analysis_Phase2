# abstract or interface 
from typing import Protocol, List, Dict, Any, runtime_checkable

@runtime_checkable
class DataReader(Protocol):  
    """Input plugin interface"""
    def read(self, file_path: str) -> None:
        ...

@runtime_checkable
class DataSink(Protocol):  
    """Output plugin interface"""
    def write(self, results: Dict[str, Any]) -> None:
        ...

class PipelineService(Protocol):
    """Inbound Abstraction: Core service receiving raw data"""
    def execute(self, raw_data: List[Dict[str, Any]]) -> None:
        ...