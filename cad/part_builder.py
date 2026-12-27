from pathlib import Path

import pythoncom
from win32com.client import VARIANT

from app.config import (
    MM_TO_M,
    PART_WIDTH_MM,
    PART_HEIGHT_MM,
    PART_DEPTH_MM,
    PART_NAME
)
from ai.schemas import CADPlan, RectangleProfile, CircleProfile
from cad.solidworks_connector import get_new_part


def create_test_block(
    app,
    output_dir: Path,
    width_mm=PART_WIDTH_MM,
    height_mm=PART_HEIGHT_MM,
    depth_mm=PART_DEPTH_MM,
    part_name=PART_NAME
):
    """
    Создаёт параметрическую деталь:
    прямоугольный эскиз на Front Plane + Boss-Extrude.
    """

    model = get_new_part(app)
    callout = VARIANT(pythoncom.VT_DISPATCH, None)

    ok = model.Extension.SelectByID2(
        "Спереди", "PLANE",
        0.0, 0.0, 0.0,
        False, 0, callout, 0
    )

    if not ok:
        raise RuntimeError("Не удалось выбрать Front Plane.")

    sketch_mgr = model.SketchManager
    sketch_mgr.InsertSketch(True)

    half_w = (width_mm * MM_TO_M) / 2.0
    half_h = (height_mm * MM_TO_M) / 2.0

    sketch_mgr.CreateCornerRectangle(
        -half_w, -half_h, 0.0,
         half_w,  half_h, 0.0
    )

    model.ClearSelection2(True)

    origin_selected = model.Extension.SelectByID2(
        "",
        "EXTSKETCHPOINT",
        0.0, 0.0, 0.0,
        False, 6, callout, 0
    )

    if not origin_selected:
        raise RuntimeError(
            "Не удалось выбрать начало координат эскиза."
        )

    sketch_mgr.FullyDefineSketch(
        True, True, 6, True, 1,
        callout, 1, callout, 1, 1
    )

    sketch_status = sketch_mgr.ActiveSketch.GetConstrainedStatus

    if sketch_status != 3:
        raise RuntimeError(
            f"Эскиз не полностью определён. Статус: {sketch_status}"
        )

    print("Эскиз полностью определён.")
    sketch_mgr.InsertSketch(True)

    depth = depth_mm * MM_TO_M

    feature = model.FeatureManager.FeatureExtrusion2(
        True, False, False, 0, 0,
        depth, 0.0,
        False, False, False, False,
        0.0, 0.0,
        False, False, False, False,
        True, True, True,
        0, 0.0, False
    )

    if feature is None:
        raise RuntimeError("SOLIDWORKS не создал Boss-Extrude.")

    model.EditRebuild3
    model.ViewZoomtofit2()

    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"{part_name}.SLDPRT"

    saved = model.SaveAs(str(target))

    if not saved:
        raise RuntimeError(f"Не удалось сохранить файл: {target}")

    return target


def create_cylinder(
    app,
    output_dir: Path,
    radius_mm: float,
    depth_mm: float,
    part_name: str
):
    """
    Создаёт цилиндр:
    круговой эскиз на Front Plane + Boss-Extrude.
    """

    model = get_new_part(app)
    callout = VARIANT(pythoncom.VT_DISPATCH, None)

    ok = model.Extension.SelectByID2(
        "Спереди", "PLANE",
        0.0, 0.0, 0.0,
        False, 0, callout, 0
    )

    if not ok:
        raise RuntimeError("Не удалось выбрать Front Plane.")

    sketch_mgr = model.SketchManager
    sketch_mgr.InsertSketch(True)

    radius = radius_mm * MM_TO_M

    sketch_mgr.CreateCircleByRadius(
        0.0, 0.0, 0.0, radius
    )

    model.ClearSelection2(True)

    origin_selected = model.Extension.SelectByID2(
        "",
        "EXTSKETCHPOINT",
        0.0, 0.0, 0.0,
        False, 6, callout, 0
    )

    if not origin_selected:
        raise RuntimeError(
            "Не удалось выбрать центр окружности."
        )

    sketch_mgr.FullyDefineSketch(
        True, True, 6, True, 1,
        callout, 1, callout, 1, 1
    )

    sketch_status = sketch_mgr.ActiveSketch.GetConstrainedStatus

    if sketch_status != 3:
        raise RuntimeError(
            f"Круговой эскиз не полностью определён. "
            f"Статус: {sketch_status}"
        )

    print("Круговой эскиз полностью определён.")
    sketch_mgr.InsertSketch(True)

    depth = depth_mm * MM_TO_M

    feature = model.FeatureManager.FeatureExtrusion2(
        True, False, False, 0, 0,
        depth, 0.0,
        False, False, False, False,
        0.0, 0.0,
        False, False, False, False,
        True, True, True,
        0, 0.0, False
    )

    if feature is None:
        raise RuntimeError("SOLIDWORKS не создал цилиндр.")

    model.EditRebuild3
    model.ViewZoomtofit2()

    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"{part_name}.SLDPRT"

    saved = model.SaveAs(str(target))

    if not saved:
        raise RuntimeError(f"Не удалось сохранить файл: {target}")

    return target


def create_part_from_plan(
    app,
    output_dir: Path,
    plan: CADPlan
):
    """
    Создаёт деталь SOLIDWORKS на основании CADPlan.
    Поддерживает прямоугольный и круговой профили.
    """

    if not isinstance(plan, CADPlan):
        raise TypeError(
            "Параметр plan должен быть объектом CADPlan."
        )

    if isinstance(plan.profile, RectangleProfile):
        return create_test_block(
            app=app,
            output_dir=output_dir,
            width_mm=plan.profile.width,
            height_mm=plan.profile.height,
            depth_mm=plan.extrusion_depth,
            part_name=plan.part_name
        )

    if isinstance(plan.profile, CircleProfile):
        return create_cylinder(
            app=app,
            output_dir=output_dir,
            radius_mm=plan.profile.radius,
            depth_mm=plan.extrusion_depth,
            part_name=plan.part_name
        )

    raise NotImplementedError(
        f"Построение профиля типа "
        f"'{plan.profile.type}' пока не реализовано."
    )
