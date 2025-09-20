import pandas as pd
from Assignment import Assignment
class ClassGrade:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.assignments = []
        self.overall_grade = None
        self._parse_csv()

    def _parse_csv(self):
        df = pd.read_csv(self.csv_file)
        
        # Parse assignments (skip Overall Grade row if present)
        for _, row in df.iterrows():
            if 'Overall Grade' in row['Assignment Name']:
                self.overall_grade = row['Percentage']
                continue
            assignment = Assignment(
                name=row['Assignment Name'],
                score=row['Score'],
                possible_points=row['Possible Points'],
                percentage=row['Percentage'],
                feedback=row.get('Feedback', '')
            )
            self.assignments.append(assignment)

    # Methods to get assignment by name
    def get_assignment(self, assignment_name):
        for assignment in self.assignments:
            if assignment.name == assignment_name:
                return assignment
        return None

    # Getters/Setters
    # def get_overall_grade(self):
    #     return self.overall_grade

    def get_overall_grade(self):
        # Read last row from CSV
        df = pd.read_csv(self.csv_file)
        last_row = df.iloc[-1]
        return last_row['Percentage']

    def get_assignments(self):
        return self.assignments
