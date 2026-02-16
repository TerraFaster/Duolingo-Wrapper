class Metrics:
    def __init__(self, name: str, quantity: int):
        self.name = name
        self.quantity = int(quantity)

    @classmethod
    def quests(cls, quantity: int):
        """The number of daily quests completed.
        \nQuests are also used in monthly challenges."""
        return cls("QUESTS", quantity)
    
    @classmethod
    def lessons(cls, quantity: int):
        """The number of lessons completed."""
        return cls("LESSONS", quantity)
    
    @classmethod
    def eighty_accuracy_lessons(cls, quantity: int):
        """The number of lessons completed with at least 80% accuracy."""
        return cls("EIGHTY_ACCURACY_LESSONS", quantity)
    
    @classmethod
    def neinety_accuracy_lessons(cls, quantity: int):
        """The number of lessons completed with at least 90% accuracy."""
        return cls("NINETY_ACCURACY_LESSONS", quantity)
    
    @classmethod
    def perfect_accuracy_lessons(cls, quantity: int):
        """The number of lessons completed with 100% accuracy."""
        return cls("PERFECT_LESSONS", quantity)
    
    @classmethod
    def five_correct_in_a_row(cls, quantity: int):
        """The number of times the user has answered five questions correctly in a row.
        \nUsually, it is 1 for each lesson completed."""
        return cls("FIVE_CORRECT_IN_A_ROW", quantity)
    
    @classmethod
    def ten_correct_in_a_row(cls, quantity: int):
        """The number of times the user has answered ten questions correctly in a row.
        \nUsually, it is 1 for each lesson completed."""
        return cls("TEN_CORRECT_IN_A_ROW", quantity)
    
    @classmethod
    def speak_challenges(cls, quantity: int):
        """The number of speak challenges completed in a lesson."""
        return cls("SPEAK_CHALLENGES", quantity)
    
    @classmethod
    def listen_challenges(cls, quantity: int):
        """The number of listen challenges completed in a lesson."""
        return cls("LISTEN_CHALLENGES", quantity)
    
    @classmethod
    def combo_xp(cls, quantity: int):
        """The number of combo XP points earned.
        \nUsually, it is 4 for each lesson with combo of correct answers completed."""
        return cls("COMBO_XP", quantity)
    
    @classmethod
    def seconds_spent_learning(cls, quantity: int):
        """The number of seconds spent on lessons."""
        return cls("SECONDS_SPENT_LEARNING", quantity)
    
    @classmethod
    def extend_streak(cls, quantity: int):
        """Integer boolean value for extending the streak.
        \nUsually, it is 1 and being sent after first lesson of the day."""
        return cls("EXTEND_STREAK", quantity)

    def __str__(self):
        return f"<Metrics {self.name}: {self.quantity}>"

    def __repr__(self):
        return str(self)
