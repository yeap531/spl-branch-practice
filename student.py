"""学生实体类。

封装单个学生的基本信息与成绩，并提供等级评定方法。
"""


class Student:
    """表示一名学生及其成绩。"""

    def __init__(self, student_id: str, name: str, score: float = 0.0):
        self.student_id = student_id
        self.name = name
        self.score = score

    def grade(self) -> str:
        """根据成绩返回等级（A/B/C/D/F）。"""
        if self.score >= 90:
            return "A"
        if self.score >= 80:
            return "B"
        if self.score >= 70:
            return "C"
        if self.score >= 60:
            return "D"
        return "F"  # C4分支: 修改不及格等级返回值

    def to_dict(self) -> dict:
        """序列化为字典，便于持久化。"""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "score": self.score,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        """从字典反序列化为 Student 对象。"""
        return cls(data["student_id"], data["name"], data["score"])

    def __repr__(self) -> str:
        return f"Student({self.student_id}, {self.name}, {self.score})"
