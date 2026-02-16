class Course:
    def __init__(
        self, 
        course_id: str, 
        title: str, 
        xp: int, 
        health_enabled: bool, 
        from_language: str, 
        learning_language: str, 
        author: str
    ):
        self.course_id = course_id

        self.title = title
        self.xp = xp
        self.health_enabled = health_enabled

        self.from_language = from_language
        self.learning_language = learning_language

        self.author = author

    @classmethod
    def from_json(cls, data: dict):
        return cls(
            course_id=data["id"], 
            title=data["title"], 
            xp=data["xp"], 
            health_enabled=data["healthEnabled"], 
            from_language=data["fromLanguage"], 
            learning_language=data["learningLanguage"], 
            author=data["authorId"]
        )

    @property
    def language_direction(self):
        return f"{self.learning_language}<-{self.from_language}"
