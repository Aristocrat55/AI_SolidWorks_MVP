from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_DIR / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PART_NAME = "Test_Block"
PART_WIDTH_MM = 100.0
PART_HEIGHT_MM = 60.0
PART_DEPTH_MM = 20.0

# SOLIDWORKS API использует метры для координат и длин.
MM_TO_M = 0.001
