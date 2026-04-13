from pathlib import Path
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator
from readmeai.generators.colors.gradients import generate_gradient_colors
from readmeai.utils.file_handler import FileHandler


class SVGBannerSettings(BaseModel):
    """
    Pydantic model for SVG configuration settings.
    """

    border_radius: float = Field(
        ..., ge=0, description="Border radius for the SVG container."
    )
    font_color: Annotated[
        str,
        StringConstraints(
            pattern=r"^#[0-9A-Fa-f]{6}$",
        ),
    ]
    font_family: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
        ),
    ]
    font_size: int = Field(..., gt=0, description="Font size for the title.")
    height: int = Field(..., gt=0, description="Height of the SVG banner.")
    pattern_opacity: float = Field(
        ..., ge=0, le=1, description="Opacity of the pattern (0-1)."
    )
    pattern_size: float = Field(
        ..., gt=0, description="Pattern size for background elements."
    )
    shadow_blur: float = Field(..., description="Blur radius for the shadow.")
    shadow_dx: float = Field(..., description="Horizontal shadow offset.")
    shadow_dy: float = Field(..., description="Vertical shadow offset.")
    shadow_opacity: float = Field(
        ..., ge=0, le=1, description="Opacity of the shadow (0-1)."
    )
    shape_opacity: float = Field(
        ..., ge=0, le=1, description="Opacity for additional shapes."
    )
    subtitle_size: int = Field(..., gt=0, description="Font size for the subtitle.")
    width: int = Field(..., gt=0, description="Width of the SVG banner.")

    model_config = ConfigDict(strict=True, extra="forbid", validate_assignment=True)

    @model_validator(mode="after")
    def validate_sizes(self) -> "SVGBannerSettings":
        """
        Ensures that the width is greater than or equal to the height.
        """
        pass


class SVGBannerConfig(BaseModel):
    """
    Pydantic model for the overall SVG configuration.
    """

    banners: dict[str, dict[str, str]] = Field(
        ..., description="Banners configuration."
    )
    settings: SVGBannerSettings

    model_config = ConfigDict(strict=True, extra="forbid")


class SVGBannerGenerator:
    """
    Generate SVG banners for the README.md file.
    """

    def __init__(self, config_file: str) -> None:
        """Validate the configuration and load the SVG template."""
        file_handler = FileHandler()
        cwd = Path(__file__).parent.parent.parent
        raw_config = file_handler.read(cwd / config_file)
        self.config = SVGBannerConfig.model_validate(raw_config)
        self.svg_template = self.config.banners["svg"]["template"]

    def generate_svg(self, title: str) -> str:
        """Generate an SVG banner for the project name and tagline."""
        pass
