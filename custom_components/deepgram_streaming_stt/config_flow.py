"""Config flow of Deepgram Streaming STT."""

from __future__ import annotations

import logging
from collections.abc import Mapping
from typing import Any

import voluptuous as vol
from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlowWithReload,
)
from homeassistant.const import CONF_API_KEY
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    BooleanSelector,
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)

from .client import DeepgramAuthError, DeepgramError, async_validate_key
from .const import (
    CONF_MODEL,
    DEFAULT_FORMAT,
    DEFAULT_MODEL,
    DOMAIN,
    MODELS,
    NAME,
    OTHER_DOMAIN,
)

_LOGGER = logging.getLogger(__name__)

KEY_SELECTOR = TextSelector(TextSelectorConfig(type=TextSelectorType.PASSWORD))
MODEL_SELECTOR = SelectSelector(
    SelectSelectorConfig(
        options=[SelectOptionDict(value=m, label=m.capitalize()) for m in MODELS],
        mode=SelectSelectorMode.DROPDOWN,
    )
)


class DeepgramStreamConfigFlow(ConfigFlow, domain=DOMAIN):
    """Ask for the key and the model."""

    VERSION = 1

    @callback
    def _other_key(self) -> str:
        """Return the key of the other Deepgram integration, if there is one."""
        for entry in self.hass.config_entries.async_entries(OTHER_DOMAIN):
            if key := str(entry.data.get(CONF_API_KEY) or "").strip():
                return key
        return ""

    async def _async_check(self, key: str) -> dict[str, str]:
        """Return the form errors for a key."""
        if not key:
            return {CONF_API_KEY: "key_missing"}
        try:
            await async_validate_key(async_get_clientsession(self.hass), key)
        except DeepgramAuthError:
            return {"base": "invalid_auth"}
        except DeepgramError:
            return {"base": "cannot_connect"}
        except Exception:
            _LOGGER.exception("Unexpected error while checking the Deepgram key")
            return {"base": "unknown"}
        return {}

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Set up with a new key, or with the one already in Home Assistant."""
        if user_input is None and self._other_key():
            return await self.async_step_reuse()
        return await self._async_setup_form("user", user_input)

    async def async_step_reuse(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Set up where the key may be left blank."""
        return await self._async_setup_form("reuse", user_input)

    async def _async_setup_form(
        self, step_id: str, user_input: dict[str, Any] | None
    ) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            key = user_input.get(CONF_API_KEY, "").strip()
            if not key and step_id == "reuse":
                key = self._other_key()
            errors = await self._async_check(key)
            if not errors:
                return self.async_create_entry(
                    title=NAME,
                    data={CONF_API_KEY: key, CONF_MODEL: user_input[CONF_MODEL]},
                )
        key_field = vol.Optional if step_id == "reuse" else vol.Required
        model = (user_input or {}).get(CONF_MODEL, DEFAULT_MODEL)
        return self.async_show_form(
            step_id=step_id,
            data_schema=vol.Schema(
                {
                    key_field(CONF_API_KEY): KEY_SELECTOR,
                    vol.Required(CONF_MODEL, default=model): MODEL_SELECTOR,
                }
            ),
            errors=errors,
        )

    async def async_step_reauth(
        self, entry_data: Mapping[str, Any]
    ) -> ConfigFlowResult:
        """Deepgram rejected the key."""
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask for a new key."""
        errors: dict[str, str] = {}
        if user_input is not None:
            key = user_input[CONF_API_KEY].strip()
            errors = await self._async_check(key)
            if not errors:
                return self.async_update_reload_and_abort(
                    self._get_reauth_entry(), data_updates={CONF_API_KEY: key}
                )
        return self.async_show_form(
            step_id="reauth_confirm",
            data_schema=vol.Schema({vol.Required(CONF_API_KEY): KEY_SELECTOR}),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlowWithReload:
        """Return the options flow."""
        return DeepgramStreamOptionsFlow()


class DeepgramStreamOptionsFlow(OptionsFlowWithReload):
    """Model and formatting."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Show or save the options."""
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        now = {**self.config_entry.data, **self.config_entry.options}
        model = now.get(CONF_MODEL, DEFAULT_MODEL)
        fields: dict[Any, Any] = {
            vol.Required(CONF_MODEL, default=model): MODEL_SELECTOR
        }
        for name, default in DEFAULT_FORMAT.items():
            fields[vol.Required(name, default=now.get(name, default))] = BooleanSelector()
        return self.async_show_form(step_id="init", data_schema=vol.Schema(fields))
