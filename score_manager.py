"""成绩管理核心逻辑。

负责学生集合的增删改查，以及平均分、最高分、最低分等统计计算。
"""

from student import Student


class ScoreManager:
    """学生成绩管理器。"""

    def __init__(self):
        self._students: dict[str, Student] = {}

    def add(self, student: Student) -> None:
        """添加学生，若学号已存在则覆盖。"""
        self._students[student.student_id] = student

    def remove(self, student_id: str) -> bool:
        """按学号删除学生，删除成功返回 True。"""
        if student_id in self._students:
            del self._students[student_id]
            return True
        return False

    def find(self, student_id: str) -> Student | None:
        """按学号查询学生。"""
        return self._students.get(student_id)

    def all_students(self) -> list[Student]:
        """返回全部学生列表。"""
        return list(self._students.values())

    def average(self) -> float:
        """计算平均分，无学生时返回 0。"""
        if not self._students:
            return 0.0
        total = sum(s.score for s in self._students.values())
        return round(total / len(self._students), 2)  # C4分支: 平均分保留2位小数

    def highest(self) -> Student | None:
        """返回成绩最高的学生。"""
        if not self._students:
            return None
        return max(self._students.values(), key=lambda s: s.score)

    def lowest(self) -> Student | None:
        """返回成绩最低的学生。"""
        if not self._students:
            return None
        return min(self._students.values(), key=lambda s: s.score)
