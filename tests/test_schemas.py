import json

import pytest
from pydantic import ValidationError

from ai.schemas import RectangleProfile, CircleProfile


# ============================================================
# RectangleProfile tests
# ============================================================

def test_rectangle_profile_accepts_valid_dimensions():
    profile = RectangleProfile(width=100.0, height=60.0)

    assert profile.width == 100.0
    assert profile.height == 60.0
    assert profile.type == "rectangle"


def test_rectangle_profile_rejects_negative_width():
    with pytest.raises(ValidationError):
        RectangleProfile(width=-100.0, height=60.0)


def test_rectangle_profile_rejects_zero_width():
    with pytest.raises(ValidationError):
        RectangleProfile(width=0.0, height=60.0)


def test_rectangle_profile_rejects_zero_height():
    with pytest.raises(ValidationError):
        RectangleProfile(width=100.0, height=0.0)


def test_rectangle_profile_rejects_negative_height():
    with pytest.raises(ValidationError):
        RectangleProfile(width=100.0, height=-60.0)


def test_rectangle_profile_rejects_string_width():
    with pytest.raises(ValidationError):
        RectangleProfile(width="100", height=60.0)


def test_rectangle_profile_rejects_string_height():
    with pytest.raises(ValidationError):
        RectangleProfile(width=100.0, height="60")


def test_rectangle_profile_rejects_infinite_width():
    with pytest.raises(ValidationError):
        RectangleProfile(width=float("inf"), height=60.0)


def test_rectangle_profile_rejects_negative_infinite_width():
    with pytest.raises(ValidationError):
        RectangleProfile(width=float("-inf"), height=60.0)


def test_rectangle_profile_rejects_nan_width():
    with pytest.raises(ValidationError):
        RectangleProfile(width=float("nan"), height=60.0)


def test_rectangle_profile_rejects_nan_height():
    with pytest.raises(ValidationError):
        RectangleProfile(width=100.0, height=float("nan"))


def test_rectangle_profile_rejects_extra_fields():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=100.0,
            height=60.0,
            depth=20.0
        )


def test_rectangle_profile_is_immutable():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        profile.width = 200.0


def test_rectangle_profile_rejects_invalid_type():
    with pytest.raises(ValidationError):
        RectangleProfile(
            type="circle",
            width=100.0,
            height=60.0
        )


def test_rectangle_profile_serializes_to_dict():
    profile = RectangleProfile(width=100.0, height=60.0)

    assert profile.model_dump() == {
        "type": "rectangle",
        "width": 100.0,
        "height": 60.0
    }


def test_rectangle_profile_serializes_to_json():
    profile = RectangleProfile(width=100.0, height=60.0)

    data = json.loads(profile.model_dump_json())

    assert data == {
        "type": "rectangle",
        "width": 100.0,
        "height": 60.0
    }


# ============================================================
# CircleProfile tests
# ============================================================

def test_circle_profile_accepts_valid_radius():
    profile = CircleProfile(radius=25.0)

    assert profile.radius == 25.0
    assert profile.type == "circle"


def test_circle_profile_rejects_negative_radius():
    with pytest.raises(ValidationError):
        CircleProfile(radius=-25.0)


def test_circle_profile_rejects_zero_radius():
    with pytest.raises(ValidationError):
        CircleProfile(radius=0.0)


def test_circle_profile_rejects_string_radius():
    with pytest.raises(ValidationError):
        CircleProfile(radius="25")


def test_circle_profile_rejects_infinite_radius():
    with pytest.raises(ValidationError):
        CircleProfile(radius=float("inf"))


def test_circle_profile_rejects_negative_infinite_radius():
    with pytest.raises(ValidationError):
        CircleProfile(radius=float("-inf"))


def test_circle_profile_rejects_nan_radius():
    with pytest.raises(ValidationError):
        CircleProfile(radius=float("nan"))


def test_circle_profile_rejects_extra_fields():
    with pytest.raises(ValidationError):
        CircleProfile(radius=25.0, diameter=50.0)


def test_circle_profile_is_immutable():
    profile = CircleProfile(radius=25.0)

    with pytest.raises(ValidationError):
        profile.radius = 50.0


def test_circle_profile_rejects_invalid_type():
    with pytest.raises(ValidationError):
        CircleProfile(
            type="rectangle",
            radius=25.0
        )


def test_circle_profile_serializes_to_dict():
    profile = CircleProfile(radius=25.0)

    assert profile.model_dump() == {
        "type": "circle",
        "radius": 25.0
    }


def test_circle_profile_serializes_to_json():
    profile = CircleProfile(radius=25.0)

    data = json.loads(profile.model_dump_json())

    assert data == {
        "type": "circle",
        "radius": 25.0
    }
