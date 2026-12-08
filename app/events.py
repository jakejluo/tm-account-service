import json
import os
from typing import Protocol

from app.models import Account

ACCOUNT_UPDATED_TOPIC = "account.updated"
ACCOUNT_UPDATED_SCHEMA_VERSION = 2


def account_updated_event(account: Account) -> dict:
    return {
        "event_type": ACCOUNT_UPDATED_TOPIC,
        "schema_version": ACCOUNT_UPDATED_SCHEMA_VERSION,
        "account_id": str(account.account_id),
        "account_holder_name": account.account_holder_name,
        "email": account.email,
        "loyalty_tier": account.loyalty_tier,
        "updated_at": account.updated_at.isoformat(),
    }


class EventPublisher(Protocol):
    def publish(self, topic: str, key: str, value: dict) -> None: ...


class InMemoryPublisher:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str, dict]] = []

    def publish(self, topic: str, key: str, value: dict) -> None:
        self.sent.append((topic, key, value))


class KafkaPublisher:
    def __init__(self, bootstrap_servers: str) -> None:
        from confluent_kafka import Producer

        self._producer = Producer({"bootstrap.servers": bootstrap_servers})

    def publish(self, topic: str, key: str, value: dict) -> None:
        self._producer.produce(topic, key=key, value=json.dumps(value).encode())
        self._producer.flush()


def build_publisher() -> EventPublisher:
    servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS")
    return KafkaPublisher(servers) if servers else InMemoryPublisher()
