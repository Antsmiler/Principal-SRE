import yaml
from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class AlertConfig(BaseModel):
    webhook_url: Optional[str]
    template: Optional[str]
    cooldown: Optional[int]
    smtp_host: Optional[str]
    smtp_port: Optional[int]
    username: Optional[str]
    password: Optional[str]
    to: Optional[str]

class RuleConfig(BaseModel):
    id: str
    type: str
    pattern: str
    window: str
    threshold: Optional[int]
    zscore: Optional[float]
    alert: str

class WatcherConfig(BaseModel):
    name: str
    path: str
    parser: str
    rules: List[str]
    anomaly_detection: Optional[Dict]

class LogSentinelConfig(BaseModel):
    watchers: List[WatcherConfig]
    rules: List[RuleConfig]
    alerts: Dict[str, AlertConfig]


def load_config(path: str) -> LogSentinelConfig:
    with open(path, "r") as f:
        data = yaml.safe_load(f)
    return LogSentinelConfig(**data)
