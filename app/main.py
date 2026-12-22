import argparse
import sys

from app.config import (
    OUTPUT_DIR,
    PART_WIDTH_MM,
    PART_HEIGHT_MM,
    PART_DEPTH_MM
)
from cad.solidworks_connector import connect_solidworks
from cad.part_builder import create_test_block


def main():
    parser = argparse.ArgumentParser(
        description="AI-SolidWorks MVP - автоматическое создание деталей"
    )

    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--connect-only", action="store_true")
    group.add_argument("--create-test-part", action="store_true")

    parser.add_argument(
        "--width",
        type=float,
        default=PART_WIDTH_MM,
        help="Ширина детали в мм"
    )

    parser.add_argument(
        "--height",
        type=float,
        default=PART_HEIGHT_MM,
        help="Высота детали в мм"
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

    if args.width <= 0 or args.height <= 0 or args.depth <= 0:
        parser.error("Все размеры должны быть больше нуля.")

    try:
        sw = connect_solidworks(visible=True)

        revision = getattr(sw, "RevisionNumber", "не определена")
        print(f"Подключение успешно. SOLIDWORKS revision: {revision}")

        if args.connect_only:
            print("Проверка подключения завершена.")
            return 0

        print(
            "Создаю деталь "
            f"{args.width} × {args.height} × {args.depth} мм..."
        )

        

        path = create_test_block(
        sw,
        OUTPUT_DIR,
        width_mm=args.width,
        height_mm=args.height,
        depth_mm=args.depth,
        part_name=args.name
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