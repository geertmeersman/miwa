"""MIWA sensor platform."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
import logging
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CURRENCY_EURO
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.typing import StateType

from . import MIWADataUpdateCoordinator
from .const import DOMAIN
from .entity import MIWAEntity
from .models import MIWAItem

_LOGGER = logging.getLogger(__name__)


@dataclass
class MIWASensorDescription(SensorEntityDescription):
    """Class to describe a MIWA sensor."""

    value_fn: Callable[[Any], StateType] | None = None


SENSOR_DESCRIPTIONS: list[MIWASensorDescription] = [
    MIWASensorDescription(key="address", icon="mdi:map-marker"),
    MIWASensorDescription(key="user", icon="mdi:face-man"),
    MIWASensorDescription(key="email", icon="mdi:email"),
    MIWASensorDescription(key="telefoon", icon="mdi:phone"),
    MIWASensorDescription(key="info", icon="mdi:information"),
    MIWASensorDescription(key="product", icon="mdi:trash-can"),
    MIWASensorDescription(key="verzending", icon="mdi:email-fast"),
    MIWASensorDescription(
        key="euro",
        icon="mdi:currency-eur",
        device_class=SensorDeviceClass.MONETARY,
        native_unit_of_measurement=CURRENCY_EURO,
    ),
    MIWASensorDescription(
        key="dumping",
        icon="mdi:truck-cargo-container",
        device_class=SensorDeviceClass.MONETARY,
        native_unit_of_measurement=CURRENCY_EURO,
    ),
    MIWASensorDescription(
        key="gewicht",
        icon="mdi:weight-kilogram",
        device_class=SensorDeviceClass.WEIGHT,
        native_unit_of_measurement="kg",
    ),
    MIWASensorDescription(
        key="container_lediging",
        icon="mdi:trash-can-outline",
        device_class=SensorDeviceClass.WEIGHT,
        native_unit_of_measurement="kg",
    ),
    MIWASensorDescription(
        key="ophaling",
        icon="mdi:truck-outline",
    ),
]

SUPPORTED_KEYS: dict[str, MIWASensorDescription] = {
    description.key: description for description in SENSOR_DESCRIPTIONS
}


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the MIWA sensors."""
    _LOGGER.debug("[sensor|async_setup_entry|async_add_entities|start]")
    coordinator: MIWADataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[MIWASensor] = []

    if coordinator.data:
        for item in coordinator.data.values():
            if description := SUPPORTED_KEYS.get(item.type):
                native_unit = (
                    item.native_unit_of_measurement
                    if item.native_unit_of_measurement is not None
                    else description.native_unit_of_measurement
                )
                sensor_description = MIWASensorDescription(
                    key=str(item.key),
                    name=item.name,
                    value_fn=description.value_fn,
                    native_unit_of_measurement=native_unit,
                    icon=description.icon,
                    device_class=description.device_class,
                )

                _LOGGER.debug("[sensor|async_setup_entry|adding] %s", item.name)
                entities.append(
                    MIWASensor(
                        coordinator=coordinator,
                        description=sensor_description,
                        item=item,
                    )
                )
            else:
                _LOGGER.debug(
                    "[sensor|async_setup_entry|no support type found] %s, type: %s",
                    item.name,
                    item.type,
                )

        async_add_entities(entities)


class MIWASensor(MIWAEntity, SensorEntity):
    """Representation of a MIWA sensor."""

    entity_description: MIWASensorDescription

    def __init__(
        self,
        coordinator: MIWADataUpdateCoordinator,
        description: MIWASensorDescription,
        item: MIWAItem,
    ) -> None:
        """Set entity ID."""
        super().__init__(coordinator, description, item)
        self.entity_id = f"sensor.{DOMAIN}_{self.item.key}"

    @property
    def native_value(self) -> StateType:
        """Return the status of the sensor."""
        state = self.item.state
        if self.entity_description.value_fn:
            return self.entity_description.value_fn(state)
        return state

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return attributes for sensor."""
        if not self.coordinator.data:
            return {}
        attributes: dict[str, Any] = {
            "last_synced": self.last_synced,
        }
        if self.item.extra_attributes:
            for attr, value in self.item.extra_attributes.items():
                attributes[attr] = value
        return attributes
