from .section_unit import SectionUnit


class CourseSection:
    def __init__(
        self, 
        section_id: str, 
        index: int, 
        name: str, 
        type: str, 
        total_units: int, 
        completed_units: int, 
        units: list[SectionUnit], 
        total_levels: dict[str, int], 
        completed_levels: dict[str, int]
    ):
        self.section_id = section_id
        self.index = index

        self.name = name
        self.type = type

        self.total_units = total_units
        self.completed_units = completed_units

        self.units = units

        self.total_levels = total_levels
        self.completed_levels = completed_levels

    @classmethod
    def from_json(cls, data: dict):
        return cls(
            section_id=data["id"], 
            index=data["index"], 
            name=data["debugName"], 
            type=data["type"], 
            total_units=data["totalUnits"], 
            completed_units=data["completedUnits"], 
            units=[
                SectionUnit(total, completed)
                for total, completed in zip(
                    data["totalLevelsPerUnit"], data["completedLevelsPerUnit"]
                )
            ], 
            total_levels=data["totalLevels"], 
            completed_levels=data["completedLevels"]
            # TODO: Maybe create a class for levels
        )
    
        # TODO: Parse these keys:
        # "cefr": { # CAN BE NONE
        #     "level": "B1",
        #     "sublevel": 1,
        #     "granularLevel": "",
        #     "scoreRange": {
        #         "first": 60,
        #         "second": 79
        #     }
        # },
        # "exampleSentence": {
        #     "exampleSentence": "I can participate in daily life in English.",
        #     "transliterationJson": null
        # },
        # "firstUnitTestNode": {
        #     "id": "7d08de17ef143ba3354341eb0c8ef6b2",
        #     "state": "unit_test",
        #     "finishedSessions": 0,
        #     "pathLevelMetadata": {
        #         "unitIndex": 12
        #     },
        #     "pathLevelClientData": {
        #         "unitIndex": 12,
        #         "skillIds": [
        #             "f477e66463586fa8986eaa98769141cd",
        #             "f477e66463586fa8986eaa98769141cd"
        #         ],
        #         "numberOfLegendarySessions": 8
        #     },
        #     "totalSessions": 6,
        #     "debugName": "Звички",
        #     "hasLevelReview": false,
        #     "type": "skill",
        #     "subtype": "regular",
        #     "isInProgressSequence": true,
        #     "dailyRefreshInfo": null,
        #     "absoluteNodeIndex": 102
        # },
        # "lastUnitReviewNode": {
        #     "id": "400289e9a19a9c95be2d63d21b93b0dc",
        #     "state": "locked",
        #     "finishedSessions": 0,
        #     "pathLevelMetadata": {
        #         "anchorSkillId": "356fc66ba6d24fe32a319e7a89438c49",
        #         "indexSinceAnchorSkill": 0,
        #         "unitIndex": 15
        #     },
        #     "pathLevelClientData": {
        #         "skillIds": [
        #             "356fc66ba6d24fe32a319e7a89438c49"
        #         ]
        #     },
        #     "totalSessions": 1,
        #     "debugName": "Unit Review 15",
        #     "hasLevelReview": false,
        #     "type": "unit_review",
        #     "subtype": "unit_review",
        #     "isInProgressSequence": true,
        #     "dailyRefreshInfo": null,
        #     "absoluteNodeIndex": 134
        # }
