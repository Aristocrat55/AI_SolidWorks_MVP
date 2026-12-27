import argparse
import sys

from app.config import (
    OUTPUT_DIR,
    PART_WIDTH_MM,
    PART_HEIGHT_MM,
    PART_DEPTH_MM
)
from ai.schemas import CADPlan, RectangleProfile, CircleProfile
from cad.solidworks_connector import connect_solidworks
from cad.part_builder import create_part_from_plan


def main():
    parser = argparse.ArgumentParser(
        description="AI-SolidWorks MVP - автоматическое создание деталей"
    )

    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--connect-only", action="store_true")
    group.add_argument("--create-test-part", action="store_true")

    parser.add_argument(
        "--profile",
        choices=["rectangle", "circle"],
        default="rectangle",
        help="Тип профиля: rectangle или circle"
    )

    parser.add_argument(
        "--width",
        type=float,
        default=PART_WIDTH_MM,
        help="Ширина прямоугольника в мм"
    )

    parser.add_argument(
        "--height",
        type=float,
        default=PART_HEIGHT_MM,
        help="Высота прямоугольника в мм"
    )

    parser.add_argument(
        "--radius",
        type=float,
        default=25.0,
        help="Радиус окружности в мм"
    )

    parser.add_argument(
        "--depth",
        type=float,
        default=PART_DEPTH_MM,
        help="Глубина детали в мм"
    )

    parser.add_argument(
        "--name",
        type=str,
        default="Parametric_Test",
        help="Имя файла детали"
    )

    args = parser.parse_args()

    try:
        if args.depth <= 0:
            parser.error("Глубина должна быть больше нуля.")

        if args.profile == "rectangle":
            if args.width <= 0 or args.height <= 0:
                parser.error(
                    "Ширина и высота должны быть больше нуля."
                )

            profile = RectangleProfile(
                width=args.width,
                height=args.height
            )

            description = (
                f"{profile.width} × {profile.height} × "
                f"{args.depth} мм"
            )

        else:
            if args.radius <= 0:
                parser.error("Радиус должен быть больше нуля.")

            profile = CircleProfile(
                radius=args.radius
            )

            description = (
                f"радиус {profile.radius} мм, "
                f"глубина {args.depth} мм"
            )

        plan = CADPlan(
            part_name=args.name,
            profile=profile,
            extrusion_depth=args.depth
        )

        print("CAD-план успешно создан и проверен.")
        print(f"Деталь: {plan.part_name}, {description}")

        sw = connect_solidworks(visible=True)

        revision = getattr(sw, "RevisionNumber", "не определена")
        print(f"Подключение успешно. SOLIDWORKS revision: {revision}")

        if args.connect_only:
            print("Проверка подключения завершена.")
            return 0

        print("Создаю деталь на основании CAD-плана...")

        path = create_part_from_plan(
            app=sw,
            output_dir=OUTPUT_DIR,
            plan=plan
        )

        print(f"Готово: {path}")
        print("Проверьте дерево FeatureManager и размеры в SOLIDWORKS.")

        return 0

    except Exception as exc:
        print(f"ОШИБКА: {exc}", file=sys.stderr)
        print(
            "Скопируйте весь текст ошибки и отправьте его в чат.",
            file=sys.stderr
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())