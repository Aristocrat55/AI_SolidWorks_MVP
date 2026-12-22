import argparse
import sys

from app.config import OUTPUT_DIR, PART_WIDTH_MM, PART_HEIGHT_MM, PART_DEPTH_MM
from cad.solidworks_connector import connect_solidworks
from cad.part_builder import create_test_block


def main():
    parser = argparse.ArgumentParser(
        description="AI-SolidWorks MVP — локальный тест SOLIDWORKS API"
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--connect-only", action="store_true")
    group.add_argument("--create-test-part", action="store_true")
    args = parser.parse_args()

    try:
        sw = connect_solidworks(visible=True)
        revision = getattr(sw, "RevisionNumber", "не определена")
        print(f"Подключение успешно. SOLIDWORKS revision: {revision}")

        if args.connect_only:
            print("Проверка подключения завершена.")
            return 0

        print(
            "Создаю тестовую деталь "
            f"{PART_WIDTH_MM} × {PART_HEIGHT_MM} × {PART_DEPTH_MM} мм..."
        )
        path = create_test_block(sw, OUTPUT_DIR)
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
