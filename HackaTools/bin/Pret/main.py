from GradesList import GradesList

if __name__ == "__main__":
    grades_list = GradesList("../GradeBooks")
    for class_grade in grades_list.get_classes():
        print("Overall Grade:", class_grade.get_overall_grade())
        for assignment in class_grade.get_assignments():
            print(assignment.get_name(), assignment.get_score())
