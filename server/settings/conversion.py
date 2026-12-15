from typing import Any


def _convert_default_substance_template_0_2_1(
    overrides: dict[str, Any],
) -> None:
    """Convert legacy 'sample_filter' template value to 'sampler_filter'.

    Older settings used the typo 'sample_filter', whereas the actual
    graph identifier in Substance 3D Designer's Sampler template is
    'sampler_filter'.
    """
    project_creation = overrides.get("project_creation")
    if not isinstance(project_creation, dict):
        return

    project_templates = project_creation.get("project_templates")
    if not isinstance(project_templates, list):
        return

    for template in project_templates:
        if not isinstance(template, dict):
            continue
        if template.get("default_substance_template") == "sample_filter":
            template["default_substance_template"] = "sampler_filter"


def convert_settings_overrides(
    source_version: str,
    overrides: dict[str, Any],
) -> dict[str, Any]:
    _convert_default_substance_template_0_2_1(overrides)
    return overrides
