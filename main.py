"""程序入口。

提供命令行交互菜单，串联成绩管理与持久化功能。
"""

from score_manager import ScoreManager
from storage import Storage
from student import Student
from utils import format_table, parse_score


def build_demo_manager() -> ScoreManager:
    """构造一组演示数据。"""
    manager = ScoreManager()
    manager.add(Student("2023110001", "张三", 92))
    manager.add(Student("2023110002", "李四", 78))
    manager.add(Student("2023110003", "王五", 64))
    return manager


def print_report(manager: ScoreManager) -> None:
    """打印成绩报表与统计信息。"""
    rows = [("学号", "姓名", "成绩", "等级")]
    for s in manager.all_students():
        rows.append((s.student_id, s.name, s.score, s.grade()))
    print(format_table(rows))
    print(f"\n平均分: {manager.average()}")
    highest = manager.highest()
    if highest:
        print(f"最高分: {highest.name} ({highest.score})")


def main() -> None:
    manager = build_demo_manager()
    print_report(manager)
    Storage().save(manager.all_students())
    print("\n数据已保存到 data.json")


if __name__ == "__main__":
    main()

# B2 分支修改: 在 main.py 末尾追加注释
