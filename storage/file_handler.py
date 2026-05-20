import json
import csv
import os


class FileHandler:

    @staticmethod
    def save_json(tasks, filename="tasks.json"):

        data = [
            task.to_dict()
            for task in tasks
        ]

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load_json(filename="tasks.json"):

        if not os.path.exists(filename):
            return []

        with open(filename, "r") as file:
            return json.load(file)

    @staticmethod
    def save_csv(tasks, filename="tasks.csv"):

        with open(filename, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Title",
                "Description",
                "Priority",
                "Completed"
            ])

            for task in tasks:
                writer.writerow([
                    task.title,
                    task.description,
                    task.priority,
                    task.completed
                ])