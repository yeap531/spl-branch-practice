"""通用工具函数。

提供输入校验与表格化输出等辅助能力。
"""


def parse_score(raw: str) -> float:
    """把字符串解析为 [0, 100] 区间内的成绩，非法时抛出 ValueError。"""
    score = float(raw)
    if score < 0 or score > 100:
        raise ValueError("成绩必须在 0 到 100 之间")
    return score


def format_table(rows: list[tuple]) -> str:
    """把若干行数据格式化为对齐的文本表格。"""
    if not rows:
        return "(无数据)"
    widths = [max(len(str(cell)) for cell in col) for col in zip(*rows)]
    lines = []
    for row in rows:
        cells = [str(cell).ljust(width) for cell, width in zip(row, widths)]
        lines.append("  ".join(cells))
    return "\n".join(lines)

# B3 分支修改: 在 utils.py 末尾追加注释
