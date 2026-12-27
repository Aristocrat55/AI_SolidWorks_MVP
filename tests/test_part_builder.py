
import pytest

from ai.schemas import CADPlan, RectangleProfile, CircleProfile
from cad import part_builder


def test_create_part_from_plan_passes_rectangle_parameters(
    monkeypatch,
    tmp_path
):
    plan = CADPlan(
        part_name="Test_Rectangle",
        profile=RectangleProfile(
            width=120.0,
            height=70.0
        ),
        extrusion_depth=30.0
    )

    expected_result = tmp_path / "Test_Rectangle.SLDPRT"
    captured = {}

    def fake_create_test_block(**kwargs):
        captured.update(kwargs)
        return expected_result

    monkeypatch.setattr(
        part_builder,
        "create_test_block",
        fake_create_test_block
    )

    result = part_builder.create_part_from_plan(
        app="fake_app",
        output_dir=tmp_path,
        plan=plan
    )

    assert result == expected_result
    assert captured == {
        "app": "fake_app",
        "output_dir": tmp_path,
        "width_mm": 120.0,
        "height_mm": 70.0,
        "depth_mm": 30.0,
        "part_name": "Test_Rectangle"
    }


def test_create_part_from_plan_rejects_invalid_plan(tmp_path):
    with pytest.raises(TypeError):
        part_builder.create_part_from_plan(
            app="fake_app",
            output_dir=tmp_path,
            plan="not a CADPlan"
        )


def test_create_part_from_plan_passes_circle_parameters(
    monkeypatch,
    tmp_path
):
    plan = CADPlan(
        part_name="Test_Cylinder",
        profile=CircleProfile(radius=25.0),
        extrusion_depth=50.0
    )

    expected_result = tmp_path / "Test_Cylinder.SLDPRT"
    captured = {}

    def fake_create_cylinder(**kwargs):
        captured.update(kwargs)
        return expected_result

    monkeypatch.setattr(
        part_builder,
        "create_cylinder",
        fake_create_cylinder,
        raising=False
    )

    result = part_builder.create_part_from_plan(
        app="fake_app",
        output_dir=tmp_path,
        plan=plan
    )

    assert result == expected_result
    assert captured == {
        "app": "fake_app",
        "output_dir": tmp_path,
        "radius_mm": 25.0,
        "depth_mm": 50.0,
        "part_name": "Test_Cylinder"
    }
