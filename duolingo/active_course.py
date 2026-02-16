from .course import Course
from .course_section import CourseSection


class ActiveCourse(Course):
    def __init__(
        self, 
        course_id: str, 
        title: str, 
        xp: int, 
        health_enabled: bool, 
        from_language: str, 
        learning_language: str, 
        author: str, 
        subject: str, 
        topic: str, 
        words_number: int, 
        sentences_number: int, 
        words_learned: int, 
        active_section_id: str, 
        skill_tree_id: str, 
        active_node_index: int, 
        active_unit_index: int, 
        active_section_index: int, 
        sections: list[CourseSection], 
        crowns: int, 
        extra_crowns: int
    ):
        super().__init__(
            course_id=course_id, 
            title=title, 
            xp=xp, 
            health_enabled=health_enabled, 
            from_language=from_language, 
            learning_language=learning_language, 
            author=author
        )

        self.subject = subject
        self.topic = topic

        self.words_number = words_number
        self.sentences_number = sentences_number
        self.words_learned = words_learned

        self.active_section_id = active_section_id
        self.skill_tree_id = skill_tree_id

        self.active_node_index = active_node_index
        self.active_unit_index = active_unit_index
        self.active_section_index = active_section_index

        self.sections = sections

        self.crowns = crowns
        self.extra_crowns = extra_crowns

    @classmethod
    def from_json(cls, data: dict):
        return cls(
            course_id=data["id"], 
            title=data["title"], 
            xp=data["xp"], 
            health_enabled=data["healthEnabled"], 
            from_language=data["fromLanguage"], 
            learning_language=data["learningLanguage"], 
            author=data["authorId"], 
            subject=data["subject"], 
            topic=data["topic"], 
            words_number=data["numberOfWords"], 
            sentences_number=data["numberOfSentences"], 
            words_learned=data["wordsLearned"], 
            active_section_id=data["activePathSectionId"], 
            skill_tree_id=data["trackingProperties"]["skill_tree_id"], 
            active_node_index=data["trackingProperties"]["path_position_active_node_index"], 
            active_unit_index=data["trackingProperties"]["path_position_active_unit_index"], 
            active_section_index=data["trackingProperties"]["path_position_active_section_index"], 
            sections=[
                CourseSection.from_json({**section, **summary}) 
                for section, summary in zip(data["pathSectioned"], data["pathSectionsSummary"]) 
                if data["pathSectioned"]["type"] != "daily_refresh"
                # TODO: Parse daily_refresh in needed?
            ],
            crowns=data["crowns"], 
            extra_crowns=data["extraCrowns"]
        )
