"""
Строгие модели данных для CAD-плана.
"""

import math
from typing import Annotated, Literal, Union

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator
)


class RectangleProfile(BaseModel):
    """Прямоугольный профиль в миллиметрах."""

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        frozen=True
    )

    type: Literal["rectangle"] = "rectangle"

    width: float = Field(gt=0, allow_inf_nan=False)
    height: float = Field(gt=0, allow_inf_nan=False)

    @field_validator("width", "height")
    @classmethod
    def validate_dimensions(cls, value: float) -> float:
        if not math.isfinite(value):
            raise ValueError("Размер должен быть конечным числом.")

        return value


class CircleProfile(BaseModel):
    """Круглый профиль в миллиметрах."""

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        frozen=True
    )

    type: Literal["circle"] = "circle"

    radius: float = Field(gt=0, allow_inf_nan=False)

    @field_validator("radius")
    @classmethod
    def validate_radius(cls, value: float) -> float:
        if not math.isfinite(value):
            raise ValueError("Радиус должен быть конечным числом.")

        return value


Profile = Annotated[
    Union[RectangleProfile, CircleProfile],
    Field(discriminator="type")
]


class CADPlan(BaseModel):
    """План построения одной детали."""

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        frozen=True
    )

    part_name: str = Field(min_length=1)

    profile: Profile

    extrusion_depth: float = Field(
        gt=0,
        allow_inf_nan=False
    )

    @field_validator("part_name")
    @classmethod
    def validate_part_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError(
                "Имя детали не должно быть пустым или состоять из пробелов."
            )

        return value

    @field_validator("extrusion_depth")
    @classmethod
    def validate_extrusion_depth(cls, value: float) -> float:
        if not math.isfinite(value):
            raise ValueError(
                "Глубина выдавливания должна быть конечным числом."
            )

        return value
