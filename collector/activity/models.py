from dataclasses import dataclass
from datetime import datetime


@dataclass
class ActivityEvent:
    application: str
    window_title: str
    timestamp: datetime