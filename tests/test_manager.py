import unittest

from models.task import Task
from services.manager import TaskManager


class TestTaskManager(unittest.TestCase):

    def setUp(self):

        self.manager = TaskManager()

        self.task = Task(
            "Study",
            "Python OOP",
            "High"
        )

    def test_add_task(self):

        self.manager.add_task(self.task)

        self.assertEqual(
            len(self.manager.tasks),
            1
        )

    def test_remove_task(self):

        self.manager.add_task(self.task)

        self.manager.remove_task("Study")

        self.assertEqual(
            len(self.manager.tasks),
            0
        )

    def test_complete_task(self):

        self.task.complete_task()

        self.assertTrue(
            self.task.completed
        )

    def test_task_title(self):

        self.assertEqual(
            self.task.title,
            "Study"
        )

    def test_priority(self):

        self.assertEqual(
            self.task.priority,
            "High"
        )


if __name__ == "__main__":
    unittest.main()