"""Models used by MIWA."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TypedDict


class MIWAConfigEntryData(TypedDict):
    """Config entry for the MIWA integration."""

    username: str | None
    password: str | None


@dataclass
class MIWAEnvironment:
    """Class to describe a MIWA environment."""

    api_endpoint: str


@dataclass
class MIWAItem:
    """MIWA item model."""

    name: str = ""
    key: str = ""
    type: str = ""
    state: str = ""
    device_key: str = ""
    device_name: str = ""
    device_model: str = ""
    device_parent_key: str = ""
    data: dict = field(default_factory=dict)
    extra_attributes: dict = field(default_factory=dict)
    native_unit_of_measurement: str = None

    def to_dict(self) -> dict:
        """Serialize to dict for storage."""
        return {
            "name": self.name,
            "key": self.key,
            "type": self.type,
            "state": self.state,
            "device_key": self.device_key,
            "device_name": self.device_name,
            "device_model": self.device_model,
            "device_parent_key": self.device_parent_key,
            "data": self.data,
            "extra_attributes": self.extra_attributes,
            "native_unit_of_measurement": self.native_unit_of_measurement,
        }

    @classmethod
    def from_dict(cls, d: dict) -> MIWAItem:
        """Deserialize from dict."""
        return cls(
            name=d.get("name", ""),
            key=d.get("key", ""),
            type=d.get("type", ""),
            state=d.get("state", ""),
            device_key=d.get("device_key", ""),
            device_name=d.get("device_name", ""),
            device_model=d.get("device_model", ""),
            device_parent_key=d.get("device_parent_key", ""),
            data=d.get("data", {}),
            extra_attributes=d.get("extra_attributes", {}),
            native_unit_of_measurement=d.get("native_unit_of_measurement"),
        )
