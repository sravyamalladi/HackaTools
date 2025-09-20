class Assignment:
    def __init__(self, name, score, possible_points, percentage, feedback):
        self.name = name
        self.score = score
        self.possible_points = possible_points
        self.percentage = percentage
        self.feedback = feedback

    # Getters
    def get_name(self):
        return self.name
    
    def get_score(self):
        return self.score
    
    def get_possible_points(self):
        return self.possible_points
    
    def get_percentage(self):
        return self.percentage
    
    def get_feedback(self):
        return self.feedback

    # Setters
    def set_score(self, score):
        self.score = score
    
    def set_feedback(self, feedback):
        self.feedback = feedback
