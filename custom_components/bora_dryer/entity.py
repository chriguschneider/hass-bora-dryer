"""Base entity for the BORA dryer integration."""
from __future__ import annotations

from typing import Any

from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import CONF_POWER_SWITCH, DOMAIN
from .coordinator import BoraDataUpdateCoordinator


def device_identifier(coordinator: BoraDataUpdateCoordinator) -> str:
    """Unique id, else the id from the last poll, else the host."""
    data = coordinator.data or {}
    return (
        coordinator.entry.unique_id
        or data.get("device_id")
        or coordinator.entry.data["host"]
    )


def identity_fields_from_poll(data: dict[str, Any] | None) -> dict[str, str]:
    """Model, firmware and serial number, only when a poll delivered them.

    Home Assistant writes every key present on ``DeviceInfo`` into the device
    registry. An explicit ``None`` (or a placeholder model) replaces the stored
    value. The dryer is usually off, so a restart would otherwise wipe the
    device page back to a bare "BORA".
    """
    if not data:
        return {}
    fields: dict[str, str] = {}
    if model := data.get("model"):
        fields["model"] = f"BORA {model}"
    if firmware := data.get("firmware_version"):
        fields["sw_version"] = firmware
    if serial := data.get("device_id"):
        fields["serial_number"] = serial
    return fields


class BoraEntity(CoordinatorEntity[BoraDataUpdateCoordinator]):
    """Shared device-info wiring for all BORA entities."""

    _attr_has_entity_name = True

    def __init__(self, coordinator: BoraDataUpdateCoordinator) -> None:
        super().__init__(coordinator)

        host = coordinator.entry.data["host"]
        info = DeviceInfo(
            identifiers={(DOMAIN, device_identifier(coordinator))},
            manufacturer="roth-kippe ag",
            name=coordinator.entry.data.get("name", "BORA"),
            configuration_url=f"http://{host}/",
            via_device=_resolve_via_device(coordinator),
        )
        info.update(identity_fields_from_poll(coordinator.data))
        self._attr_device_info = info


def _resolve_via_device(
    coordinator: BoraDataUpdateCoordinator,
) -> tuple[str, str] | None:
    """Map the configured upstream power-switch entity to its device identifier.

    Lets HA show the BORA as connected through the upstream device (e.g. a
    Shelly), so both appear linked in the device hierarchy without merging
    entities.
    """
    power_switch = coordinator.entry.options.get(CONF_POWER_SWITCH)
    if not power_switch:
        return None

    ent_entry = er.async_get(coordinator.hass).async_get(power_switch)
    if not ent_entry or not ent_entry.device_id:
        return None

    dev_entry = dr.async_get(coordinator.hass).async_get(ent_entry.device_id)
    if not dev_entry or not dev_entry.identifiers:
        return None

    return next(iter(dev_entry.identifiers))
