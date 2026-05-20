import re


class Task:

    def __init__(self, title, description, priority="Medium"):
        self.title = title
        self.description = description
        self.priority = priority
        self.completed = False

    def complete_task(self):
        self.completed = True

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "completed": self.completed
        }

    def __str__(self):
        status = "Done" if self.completed else "Pending"

        return f"{self.title} - {self.priority} - {status}"


# Inheritance + Polymorphism
class PriorityTask(Task):

    def __init__(self, title, description, priority, deadline):

        super().__init__(title, description, priority)

        # Regex validation
        pattern = r"^\d{4}-\d{2}-\d{2}$"

        if not re.match(pattern, deadline):
            raise ValueError(
                "Deadline must be YYYY-MM-DD"
            )

        self.deadline = deadline

    # Polymorphism
    def __str__(self):
        return (
            f"{self.title} - "
            f"{self.priority} - "
            f"Deadline: {self.deadline}"
        )