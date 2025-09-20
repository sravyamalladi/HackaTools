import os
from ClassGrade import ClassGrade  # Corrected import

class GradesList:
    def __init__(self, directory):
        self.directory = directory
        print(f"Looking for CSV files in: {os.path.abspath(self.directory)}")  # Debugging statement
        self.directory = directory
        self.classes = []
        self._load_classes()

    def _load_classes(self):
        for file_name in os.listdir(self.directory):
            if file_name.endswith('.csv'):
                file_path = os.path.join(self.directory, file_name)
                class_grade = ClassGrade(file_path)  # Corrected instantiation
                self.classes.append(class_grade)

    def get_classes(self):
        return self.classes