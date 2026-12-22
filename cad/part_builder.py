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

    SOLIDWORKS API ожидает длины в метрах.
    """

    model = get_new_part(app)
    model_name = part_name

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

    # Переводим размеры из миллиметров в метры.
    half_w = (width_mm * MM_TO_M) / 2.0
    half_h = (height_mm * MM_TO_M) / 2.0

    # Создаём прямоугольник по центру начала координат.
    sketch_mgr.CreateCornerRectangle(
        -half_w, -half_h, 0.0,
         half_w,  half_h, 0.0
    )

    # Выбираем начало координат эскиза.
    model.ClearSelection2(True)

    origin_selected = model.Extension.SelectByID2(
        "",
        "EXTSKETCHPOINT",
        0.0, 0.0, 0.0,
        False,
        6,
        callout,
        0
    )

    if not origin_selected:
        raise RuntimeError(
            "Не удалось выбрать начало координат эскиза."
        )

    # Автоматически определяем эскиз.
    sketch_mgr.FullyDefineSketch(
        True, True, 6, True, 1,
        callout, 1, callout, 1, 1
    )

    # Проверяем статус эскиза.
    sketch_status = sketch_mgr.ActiveSketch.GetConstrainedStatus

    if sketch_status != 3:
        raise RuntimeError(
            f"Эскиз не полностью определён. Статус: {sketch_status}"
        )

    print("Эскиз полностью определён.")

    # Завершаем редактирование эскиза.
    sketch_mgr.InsertSketch(True)

    # Создаём Boss-Extrude.
    depth = depth_mm * MM_TO_M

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

    # Перестраиваем модель и подгоняем масштаб.
    model.EditRebuild3
    model.ViewZoomtofit2()

    # Сохраняем деталь.
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"{model_name}.SLDPRT"

    print("Save target:", target.resolve())
    print("Model title:", model.GetTitle)
    print("Model path:", model.GetPathName)

    saved = model.SaveAs(str(target))

    if not saved:
        raise RuntimeError(
            f"Не удалось сохранить файл: {target}"
        )

    return target
