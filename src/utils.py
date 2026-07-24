"""通用工具函数。"""

from pathlib import Path


def ensure_output_dir(output_dir: Path) -> Path:
    """确保输出目录存在并返回其路径。"""
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def validate_excel_path(path: Path) -> Path:
    """校验 Excel 文件路径是否有效。"""
    if not path.exists():
        raise FileNotFoundError(f"文件不存在: {path}")
    if path.suffix.lower() not in {".xlsx", ".xls"}:
        raise ValueError(f"不支持的文件格式: {path.suffix}")
    return path
