from typing import List, Dict
from dataclasses import dataclass

@dataclass
class ScrapeResult:
    original_text: str
    entities: List[str]
    metadata: Dict[str, str]