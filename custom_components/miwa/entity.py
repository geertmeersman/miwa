"""Base MIWA entity."""

from __future__ import annotations

import logging

from homeassistant.core import callback
from homeassistant.helpers.device_registry import (
    ChildDeviceInfo,
    DeviceEntryType,
    async_get as dr_async_get,
)
from homeassistant.helpers.entity import DeviceInfo, EntityDescription
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import MIWADataUpdateCoordinator
from .const import ATTRIBUTION, DOMAIN, NAME, UNRECORDED_ATTRIBUTES, VERSION, WEBSITE
from .models import MIWAItem
from .utils import sensor_name

_LOGGER = logging.getLogger(__name__)


class MIWAEntity(CoordinatorEntity[MIWADataUpdateCoordinator]):
    """Base MIWA entity."""

    _attr_attribution = ATTRIBUTION
    _unrecorded_attributes = frozenset(UNRECORDED_ATTRIBUTES)

    def __init__(
        self,
        coordinator: MIWADataUpdateCoordinator,
        description: EntityDescription,
        item: MIWAItem,
    ) -> None:
        """Initialize MIWA entities."""
        super().__init__(coordinator)
        self.entity_description = description
        self._item = item
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, str(self.item.device_key))},
            name=self.item.device_name,
            manufacturer=NAME,
            configuration_url=WEBSITE,
            entry_type=DeviceEntryType.SERVICE,
            model=self.item.device_model,
            sw_version=VERSION,
        )
        if self.item.device_parent_key:
            dev_reg = dr_async_get(coordinator.hass)
            parent = dev_reg.async_get_device_by_identifier(
                (DOMAIN, self.item.device_parent_key),
                coordinator.config_entry.entry_id,
            )
            if parent:
                self._attr_device_info = ChildDeviceInfo(
                    identifiers={(DOMAIN, str(self.item.device_key))},
                    name=self.item.device_name,
                    parent_device_id=parent.id,
                )

        self._attr_unique_id = f"{DOMAIN}_{self.item.key}"
        self._key = self.item.key
        self.client = coordinator.client
        self._attr_name = sensor_name(self.item.name)
        _LOGGER.debug("[MIWAEntity|init] %s", self._key)

    @property
    def last_synced(self) -> str | None:
        """Return the last successful sync timestamp from the coordinator."""
        return self.coordinator.last_synced

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        if self.coordinator.data and self._key in self.coordinator.data:
            self._item = self.coordinator.data[self._key]
            self.async_write_ha_state()
            return

        _LOGGER.debug(
            "[MIWAEntity|_handle_coordinator_update] %s: async_write_ha_state ignored since API fetch failed or not found",
            self._attr_unique_id,
        )

    @property
    def item(self) -> MIWAItem:
        """Return the product for this entity."""
        return self._item

    @property
    def available(self) -> bool:
        """Return if entity is available."""
        return self._item is not None

    async def async_update(self) -> None:
        """Update the entity. Only used by the generic entity update service."""
        return
