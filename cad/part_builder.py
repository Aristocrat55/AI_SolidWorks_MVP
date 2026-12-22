from pathlib import Path
import pythoncom
from win32com.client import VARIANT

from app.config import (
    MM_TO_M, PART_WIDTH_MM, PART_HEIGHT_MM, PART_DEPTH_MM, PART_NAME
)
from cad.solidworks_connector import get_new_part


def create_test_block(app, output_dir: Path):
    """
    Создаёт тестовую параметрическую деталь:
    прямоугольный эскиз на Front Plane + Boss-Extrude 20 мм.

    SOLIDWORKS API ожидает длины в метрах.
    """
    model = get_new_part(app)
    model_name = PART_NAME

    # Выбираем базовую плоскость.
    callout = VARIANT(pythoncom.VT_DISPATCH, None)

    ok = model.Extension.SelectByID2(
        "Спереди",
        "PLANE",
        0.0, 0.0, 0.0,
        False,
        0,
        callout,
        0
    )

    if not ok:
        raise RuntimeError("Не удалось выбрать Front Plane.")

    sketch_mgr = model.SketchManager
    sketch_mgr.InsertSketch(True)

    half_w = (PART_WIDTH_MM * MM_TO_M) / 2.0
    half_h = (PART_HEIGHT_MM * MM_TO_M) / 2.0

    # Прямоугольник по центру начала координат.
    sketch_mgr.CreateCornerRectangle(
        -half_w, -half_h, 0.0,
         half_w,  half_h, 0.0
    )
    sketch_mgr.InsertSketch(True)

    #model.ClearSelection2(True)

    # FeatureExtrusion2:
    # Blind end condition = 0; depth задаётся в метрах.
    depth = PART_DEPTH_MM * MM_TO_M
    feature = model.FeatureManager.FeatureExtrusion2(
        True,       # Sd: создать выступ
        False,      # Flip
        False,      # Dir
        0,          # T1: Blind
        0,          # T2
        depth,      # D1
        0.0,        # D2
        False,      # Dchk1
        False,      # Dchk2
        False,      # Ddir1
        False,      # Ddir2
        0.0,        # Dang1
        0.0,        # Dang2
        False,      # OffsetReverse1
        False,      # OffsetReverse2
        False,      # TranslateSurface1
        False,      # TranslateSurface2
        True,       # Merge
        True,       # UseFeatScope
        True,       # UseAutoSelect
        0,          # T0: Start condition
        0.0,        # StartOffset
        False       # FlipStartOffset
    )

    if feature is None:
        raise RuntimeError(
            "SOLIDWORKS не создал Boss-Extrude. "
            "Проверьте, что эскиз замкнут и корректно выбран."
        )

    #model.EditRebuild3()
    model.EditRebuild3
    model.ViewZoomtofit2()

    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"{model_name}.SLDPRT"

    print("Save target:", target.resolve())
    print("Model title:", model.GetTitle)
    print("Model path:", model.GetPathName)

    # swSaveAsCurrentVersion = 0; silent = 1; saveAsCopy = 0
    saved = model.SaveAs(str(target))

    if not saved:
        raise RuntimeError(
            f"Не удалось сохранить файл: {target}"
        )

    return target
