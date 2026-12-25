import json

import pytest
from pydantic import ValidationError

from ai.schemas import RectangleProfile


def test_rectangle_profile_accepts_valid_dimensions():
    profile = RectangleProfile(
        width=100.0,
        height=60.0
    )

    assert profile.width == 100.0
    assert profile.height == 60.0
    assert profile.type == "rectangle"


def test_rectangle_profile_rejects_negative_width():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=-100.0,
            height=60.0
        )


def test_rectangle_profile_rejects_zero_width():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=0.0,
            height=60.0
        )


def test_rectangle_profile_rejects_zero_height():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=100.0,
            height=0.0
        )


def test_rectangle_profile_rejects_negative_height():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=100.0,
            height=-60.0
        )


def test_rectangle_profile_rejects_string_width():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width="100",
            height=60.0
        )


def test_rectangle_profile_rejects_string_height():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=100.0,
            height="60"
        )


def test_rectangle_profile_rejects_infinite_width():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=float("inf"),
            height=60.0
        )


def test_rectangle_profile_rejects_negative_infinite_width():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=float("-inf"),
            height=60.0
        )


def test_rectangle_profile_rejects_nan_width():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=float("nan"),
            height=60.0
        )


def test_rectangle_profile_rejects_nan_height():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=100.0,
            height=float("nan")
        )


def test_rectangle_profile_rejects_extra_fields():
    with pytest.raises(ValidationError):
        RectangleProfile(
            width=100.0,
            height=60.0,
            depth=20.0
        )


def test_rectangle_profile_is_immutable():
    profile = RectangleProfile(
        width=100.0,
        height=60.0
    )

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
    profile = RectangleProfile(
        width=100.0,
        height=60.0
    )

    assert profile.model_dump() == {
        "type": "rectangle",
        "width": 100.0,
        "height": 60.0
    }


def test_rectangle_profile_serializes_to_json():
    profile = RectangleProfile(
        width=100.0,
        height=60.0
    )

    data = json.loads(profile.model_dump_json())

    assert data == {
        "type": "rectangle",
        "width": 100.0,
        "height": 60.0
    }
