"""数据持久化模块。

负责把学生数据以 JSON 格式读写到本地文件。
"""

import json
import os

from student import Student


class Storage:
    """基于 JSON 文件的简单存储。"""

    def __init__(self, path: str = "data.json"):
        self.path = path

    def save(self, students: list[Student]) -> None:
        """把学生列表写入文件。"""
        data = [s.to_dict() for s in students]
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self) -> list[Student]:
        """从文件加载学生列表，文件不存在时返回空列表。"""
        if not os.path.exists(self.path):
            return []
        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [Student.from_dict(item) for item in data]
