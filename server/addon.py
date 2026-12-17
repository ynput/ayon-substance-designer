from typing import Any, Type

from ayon_server.addons import BaseServerAddon

from .settings import SubstanceDesignerSettings, DEFAULT_SD_SETTINGS
from .settings.conversion import convert_settings_overrides


class SubstanceDesignerAddon(BaseServerAddon):
    settings_model: Type[SubstanceDesignerSettings] = SubstanceDesignerSettings

    async def get_default_settings(self):
        settings_model_cls = self.get_settings_model()
        return settings_model_cls(**DEFAULT_SD_SETTINGS)

    async def convert_settings_overrides(
        self,
        source_version: str,
        overrides: dict[str, Any],
    ) -> dict[str, Any]:
        convert_settings_overrides(source_version, overrides)
        return await super().convert_settings_overrides(
            source_version, overrides
        )
