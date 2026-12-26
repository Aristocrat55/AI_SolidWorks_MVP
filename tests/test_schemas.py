import json

import pytest
from pydantic import ValidationError

from ai.schemas import RectangleProfile, CircleProfile, CADPlan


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


# ============================================================
# CADPlan tests
# ============================================================

def test_cad_plan_accepts_rectangle_profile():
    profile = RectangleProfile(width=100.0, height=60.0)

    plan = CADPlan(
        part_name="Test_Rectangle",
        profile=profile,
        extrusion_depth=20.0
    )

    assert plan.part_name == "Test_Rectangle"
    assert isinstance(plan.profile, RectangleProfile)
    assert plan.extrusion_depth == 20.0


def test_cad_plan_accepts_circle_profile():
    profile = CircleProfile(radius=25.0)

    plan = CADPlan(
        part_name="Test_Cylinder",
        profile=profile,
        extrusion_depth=50.0
    )

    assert plan.part_name == "Test_Cylinder"
    assert isinstance(plan.profile, CircleProfile)
    assert plan.extrusion_depth == 50.0


def test_cad_plan_rejects_empty_part_name():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        CADPlan(
            part_name="",
            profile=profile,
            extrusion_depth=20.0
        )


def test_cad_plan_rejects_whitespace_part_name():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        CADPlan(
            part_name="   ",
            profile=profile,
            extrusion_depth=20.0
        )


def test_cad_plan_rejects_zero_extrusion_depth():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        CADPlan(
            part_name="Test_Part",
            profile=profile,
            extrusion_depth=0.0
        )


def test_cad_plan_rejects_negative_extrusion_depth():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        CADPlan(
            part_name="Test_Part",
            profile=profile,
            extrusion_depth=-20.0
        )


def test_cad_plan_rejects_string_extrusion_depth():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        CADPlan(
            part_name="Test_Part",
            profile=profile,
            extrusion_depth="20"
        )


def test_cad_plan_rejects_infinite_extrusion_depth():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        CADPlan(
            part_name="Test_Part",
            profile=profile,
            extrusion_depth=float("inf")
        )


def test_cad_plan_rejects_nan_extrusion_depth():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        CADPlan(
            part_name="Test_Part",
            profile=profile,
            extrusion_depth=float("nan")
        )


def test_cad_plan_rejects_extra_fields():
    profile = RectangleProfile(width=100.0, height=60.0)

    with pytest.raises(ValidationError):
        CADPlan(
            part_name="Test_Part",
            profile=profile,
            extrusion_depth=20.0,
            material="Steel"
        )


def test_cad_plan_is_immutable():
    profile = RectangleProfile(width=100.0, height=60.0)

    plan = CADPlan(
        part_name="Test_Part",
        profile=profile,
        extrusion_depth=20.0
    )

    with pytest.raises(ValidationError):
        plan.extrusion_depth = 30.0


def test_cad_plan_rejects_invalid_profile_type():
    with pytest.raises(ValidationError):
        CADPlan(
            part_name="Test_Part",
            profile={
                "type": "triangle",
                "radius": 25.0
            },
            extrusion_depth=20.0
        )


def test_cad_plan_serializes_rectangle_profile_to_dict():
    profile = RectangleProfile(width=100.0, height=60.0)

    plan = CADPlan(
        part_name="Test_Rectangle",
        profile=profile,
        extrusion_depth=20.0
    )

    assert plan.model_dump() == {
        "part_name": "Test_Rectangle",
        "profile": {
            "type": "rectangle",
            "width": 100.0,
            "height": 60.0
        },
        "extrusion_depth": 20.0
    }


def test_cad_plan_serializes_circle_profile_to_json():
    profile = CircleProfile(radius=25.0)

    plan = CADPlan(
        part_name="Test_Cylinder",
        profile=profile,
        extrusion_depth=50.0
    )

    data = json.loads(plan.model_dump_json())

    assert data == {
        "part_name": "Test_Cylinder",
        "profile": {
            "type": "circle",
            "radius": 25.0
        },
        "extrusion_depth": 50.0
    }
