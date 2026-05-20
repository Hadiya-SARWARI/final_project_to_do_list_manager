from models.task import Task


# Decorator
def log_action(func):
    def wrapper(*args, **kwargs):
        print(f"Running: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


class TaskManager:

    def __init__(self):
        self.tasks = []

    @log_action
    def add_task(self, task):
        self.tasks.append(task)

    @log_action
    def remove_task(self, title):
        self.tasks = [
            task for task in self.tasks
            if task.title != title
        ]

    def show_tasks(self):
        for task in self.tasks:
            print(task)

    # Generator
    def completed_tasks_generator(self):
        for task in self.tasks:
            if task.completed:
                yield task

    # Filter + lambda
    def filter_high_priority(self):
        return list(
            filter(
                lambda t: t.priority == "High",
                self.tasks
            )
        )

    # Map + lambda
    def get_task_titles(self):
        return list(
            map(
                lambda t: t.title,
                self.tasks
            )
        )