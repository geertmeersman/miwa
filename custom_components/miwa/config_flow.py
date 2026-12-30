"""Config flow to configure the MIWA integration."""

from abc import ABC, abstractmethod
import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry, ConfigFlow, OptionsFlow
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowHandler, FlowResult
import homeassistant.helpers.config_validation as cv
from homeassistant.helpers.selector import (
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)
from homeassistant.helpers.typing import Undefined
import voluptuous as vol

from .client import MIWAClient
from .const import DOMAIN, NAME
from .exceptions import BadCredentialsException, MIWAServiceException
from .models import MIWAConfigEntryData

_LOGGER = logging.getLogger(__name__)

DEFAULT_ENTRY_DATA: MIWAConfigEntryData = {
    CONF_EMAIL: None,
    CONF_PASSWORD: None,
}


class MIWACommonFlow(ABC, FlowHandler):
    """Base class for MIWA flows."""

    def __init__(self, initial_data: MIWAConfigEntryData) -> None:
        """Initialize MIWACommonFlow."""
        self.initial_data = initial_data
        self.new_entry_data: MIWAConfigEntryData = {}
        self.new_title: str | None = None

    @abstractmethod
    def finish_flow(self) -> FlowResult:
        """Finish the flow."""

    def new_data(self) -> dict[str, Any]:
        """Construct new data."""
        return {**DEFAULT_ENTRY_DATA, **self.initial_data, **self.new_entry_data}

    async def async_validate_input(self, user_input: dict[str, Any]) -> Any:
        """Validate user credentials."""
        client = MIWAClient(
            email=user_input[CONF_EMAIL],
            password=user_input[CONF_PASSWORD],
        )
        return await self.hass.async_add_executor_job(client.login)

    async def async_step_connection_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Handle connection configuration."""
        errors: dict[str, str] = {}

        if user_input is not None:
            merged_input = {**self.new_data(), **user_input}
            test = await self.test_connection(merged_input)
            if not test["errors"]:
                self.new_title = merged_input[CONF_EMAIL]
                self.new_entry_data = {
                    CONF_EMAIL: merged_input[CONF_EMAIL],
                    CONF_PASSWORD: merged_input[CONF_PASSWORD],
                }
                await self.async_set_unique_id(f"{DOMAIN}_{merged_input[CONF_EMAIL]}")
                self._abort_if_unique_id_configured()
                _LOGGER.debug("New account %s added", self.new_title)
                return self.finish_flow()
            errors = test["errors"]

        fields = {
            vol.Required(CONF_EMAIL): TextSelector(
                TextSelectorConfig(type=TextSelectorType.EMAIL, autocomplete="email")
            ),
            vol.Required(CONF_PASSWORD): TextSelector(
                TextSelectorConfig(
                    type=TextSelectorType.PASSWORD, autocomplete="current-password"
                )
            ),
        }
        return self.async_show_form(
            step_id="connection_init",
            data_schema=vol.Schema(fields),
            errors=errors,
        )

    async def test_connection(self, user_input: dict[str, Any] | None = None) -> dict:
        """Test the connection to MIWA."""
        errors: dict[str, str] = {}
        profile: dict[str, Any] = {}

        if user_input is not None:
            merged_input = {**self.new_data(), **user_input}
            try:
                user_info = await self.async_validate_input(merged_input)
                if isinstance(user_info, dict):
                    profile = user_info
            except AssertionError as exception:
                errors["base"] = "cannot_connect"
                _LOGGER.debug("[test_connection] AssertionError %s", exception)
            except ConnectionError:
                errors["base"] = "cannot_connect"
            except MIWAServiceException:
                errors["base"] = "service_error"
            except BadCredentialsException:
                errors["base"] = "invalid_auth"
            except Exception as exception:
                errors["base"] = "unknown"
                _LOGGER.debug("[test_connection] unexpected error: %s", exception)
        return {"profile": profile, "errors": errors}

    async def async_step_password(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure password."""
        errors: dict[str, str] = {}

        if user_input is not None:
            merged_input = {**self.new_data(), **user_input}
            test = await self.test_connection(merged_input)
            if not test["errors"]:
                self.new_entry_data = {
                    **self.new_entry_data,
                    CONF_PASSWORD: merged_input[CONF_PASSWORD],
                }
                _LOGGER.debug(
                    "Password changed for %s",
                    test["profile"].get("email") or self.initial_data.get(CONF_EMAIL),
                )
                return self.finish_flow()
            errors = test["errors"]

        fields = {
            vol.Required(CONF_PASSWORD): cv.string,
        }
        return self.async_show_form(
            step_id="password",
            data_schema=self.add_suggested_values_to_schema(
                vol.Schema(fields),
                {**self.initial_data, CONF_PASSWORD: None},
            ),
            errors=errors,
        )


class MIWAOptionsFlow(MIWACommonFlow, OptionsFlow):
    """Handle MIWA options."""

    def __init__(self, config_entry: ConfigEntry) -> None:
        """Initialize Miwa options flow."""
        super().__init__(initial_data=dict(config_entry.data))  # type: ignore[arg-type]

    @callback
    def finish_flow(self) -> FlowResult:
        """Update the ConfigEntry and finish the flow."""
        new_data = {**DEFAULT_ENTRY_DATA, **self.initial_data, **self.new_entry_data}

        if self.config_entry:
            self.hass.config_entries.async_update_entry(
                self.config_entry,
                data=new_data,
                title=self.new_title or Undefined,
            )
            self.hass.async_create_task(
                self.hass.config_entries.async_reload(self.config_entry.entry_id)
            )
        return self.async_create_entry(title="", data={})

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manage MIWA options."""
        return self.async_show_menu(
            step_id="init",
            menu_options=[
                "password",
            ],
        )


class MIWAConfigFlow(MIWACommonFlow, ConfigFlow, domain=DOMAIN):
    """Handle a config flow for MIWA."""

    VERSION = 3

    def __init__(self) -> None:
        """Initialize MIWA Config Flow."""
        super().__init__(initial_data=DEFAULT_ENTRY_DATA)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> MIWAOptionsFlow:
        """Get the options flow for this handler."""
        return MIWAOptionsFlow(config_entry)

    @callback
    def finish_flow(self) -> FlowResult:
        """Create the ConfigEntry."""
        title = self.new_title or NAME
        return self.async_create_entry(
            title=title,
            data={**DEFAULT_ENTRY_DATA, **self.new_entry_data},
        )

    async def async_step_user(self, user_input: dict | None = None) -> FlowResult:
        """Handle a flow initialized by the user."""
        return await self.async_step_connection_init()
