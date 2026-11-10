"""项目路径的唯一配置；从脚本位置定位，与当前工作目录无关。"""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
REPORT_DIR = ROOT / "个人报告"
DATA_DIR = ROOT / "数据"
FIGURE_DIR = ROOT / "图件"
MATERIAL_DIR = ROOT / "资料"
BUILD_DIR = ROOT / "构建"
ANNOTATIONS = DATA_DIR / "标注数据.json"
TRANSITIONS = DATA_DIR / "转移统计.json"
REPORT_BLOCKS = BUILD_DIR / "报告结构.json"
for directory in (REPORT_DIR, DATA_DIR, FIGURE_DIR, BUILD_DIR):
    directory.mkdir(parents=True, exist_ok=True)
