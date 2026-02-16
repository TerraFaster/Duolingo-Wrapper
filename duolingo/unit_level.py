class UnitLevel:
    def __init__(
        self, 
        level_id: str, 
        name: str, 
        state: str, 
        total_sessions: int, 
        completed_sessions: int, 
        skill_id: str, 
        type: str, 
        subtype: str, 
        absolute_index: int, 
        has_level_review: bool, 
        is_in_progress_sequence: bool
    ):
        self.level_id = level_id
        self.name = name
        self.state = state
        self.total_sessions = total_sessions
        self.completed_sessions = completed_sessions
        self.skill_id = skill_id
        self.type = type
        self.subtype = subtype
        self.absolute_index = absolute_index
        self.has_level_review = has_level_review
        self.is_in_progress_sequence = is_in_progress_sequence

    @property
    def is_locked(self):
        return self.state == "locked"
    
    @property
    def is_passed(self):
        return self.state == "passed"
    
    @property
    def is_active(self):
        return self.state == "active"
    
    @property
    def is_unit_test(self):
        return self.state == "unit_test"


class Lesson(UnitLevel):
    """Unit level that represents a lesson."""
    def __init__(
        self, 
        level_id: str, 
        name: str, 
        state: str, 
        total_sessions: int, 
        completed_sessions: int, 
        skill_id: str, 
        type: str, 
        subtype: str, 
        absolute_index: int, 
        has_level_review: bool, 
        is_in_progress_sequence: bool, 
        crown_level_index: int, 
        hard_mode_level_index: int, 
        prior_srs_in_unit_number: int, 
        spaced_repetition_skill_ids: list[str], 
        teaching_objective: str
    ):
        super().__init__(
            level_id, name, state, total_sessions, completed_sessions, 
            skill_id, type, subtype, absolute_index, has_level_review, 
            is_in_progress_sequence
        )

        self.crown_level_index = crown_level_index
        self.hard_mode_level_index = hard_mode_level_index
        self.prior_srs_in_unit_number = prior_srs_in_unit_number
        self.spaced_repetition_skill_ids = spaced_repetition_skill_ids
        self.teaching_objective = teaching_objective

    @classmethod
    def from_json(cls, data: dict):
        return cls(
            level_id=data["id"], 
            name=data["debugName"], 
            state=data["state"], 
            total_sessions=data["totalSessions"], 
            completed_sessions=data["finishedSessions"], 
            skill_id=data["pathLevelClientData"]["skillId"], 
            type=data["type"], 
            subtype=data["subtype"], 
            absolute_index=data["absoluteNodeIndex"], 
            has_level_review=data["hasLevelReview"], 
            is_in_progress_sequence=data["isInProgressSequence"], 
            crown_level_index=data["pathLevelClientData"]["crownLevelIndex"], 
            hard_mode_level_index=data["pathLevelClientData"]["hardModeLevelIndex"], 
            prior_srs_in_unit_number=data["pathLevelClientData"]["numPriorSRSInUnit"], 
            spaced_repetition_skill_ids=data["pathLevelClientData"]["spacedRepetitionSkillIds"], 
            teaching_objective=data["pathLevelClientData"]["teachingObjective"]
        )
    

class Story(UnitLevel):
    """Unit level that represents a story.
    \nHas skill_id as story_id and story_id is a slightly modified name of the story."""
    def __init__(
        self, 
        level_id: str, 
        name: str, 
        state: str, 
        total_sessions: int, 
        completed_sessions: int, 
        skill_id: str, 
        type: str, 
        subtype: str, 
        absolute_index: int, 
        has_level_review: bool, 
        is_in_progress_sequence: bool, 
        tree_id: str, 
        mode: str, 
        eligible_modes: list[str], 
        translated_name: str, 
        fixed_xp_award: int
    ):
        super().__init__(
            level_id, name, state, total_sessions, completed_sessions, 
            skill_id, type, subtype, absolute_index, has_level_review, 
            is_in_progress_sequence
        )

        self.story_id = skill_id
        self.tree_id = tree_id
        self.mode = mode
        self.eligible_modes = eligible_modes
        self.translated_name = translated_name
        self.fixed_xp_award = fixed_xp_award

    @classmethod
    def from_json(cls, data: dict):
        return cls(
            level_id=data["id"], 
            name=data["debugName"], 
            state=data["state"], 
            total_sessions=data["totalSessions"], 
            completed_sessions=data["finishedSessions"], 
            skill_id=data["pathLevelClientData"]["storyId"], # Use storyId instead of skillId
            type=data["type"], 
            subtype=data["subtype"], 
            absolute_index=data["absoluteNodeIndex"], 
            has_level_review=data["hasLevelReview"], 
            is_in_progress_sequence=data["isInProgressSequence"], 
            tree_id=data["pathLevelMetadata"]["treeId"], 
            mode=data["pathLevelClientData"]["mode"], 
            eligible_modes=data["pathLevelClientData"]["eligibleModes"], 
            translated_name=data["pathLevelClientData"]["storyName"], 
            fixed_xp_award=data["pathLevelClientData"]["fixedXpAward"]
        )
    

class Chest(UnitLevel):
    """Unit level that represents a chest.
    \nNamed PATH_CHEST in the API."""
    def __init__(
        self, 
        level_id: str, 
        name: str, 
        state: str, 
        total_sessions: int, 
        completed_sessions: int, 
        skill_id: str, 
        type: str, 
        subtype: str, 
        absolute_index: int, 
        has_level_review: bool, 
        is_in_progress_sequence: bool, 
        tree_id: str, 
        anchor_skill_id: str, 
        index_since_anchor: int
    ):
        super().__init__(
            level_id, name, state, total_sessions, completed_sessions, 
            skill_id, type, subtype, absolute_index, has_level_review, 
            is_in_progress_sequence
        )

        self.tree_id = tree_id
        self.anchor_skill_id = anchor_skill_id
        self.index_since_anchor = index_since_anchor

    @classmethod
    def from_json(cls, data: dict):
        return cls(
            level_id=data["id"], 
            name=data["debugName"], 
            state=data["state"], 
            total_sessions=data["totalSessions"], 
            completed_sessions=data["finishedSessions"], 
            skill_id=None, # Chests don't have skill_id
            type=data["type"], 
            subtype=data["subtype"], 
            absolute_index=data["absoluteNodeIndex"], 
            has_level_review=data["hasLevelReview"], 
            is_in_progress_sequence=data["isInProgressSequence"], 
            tree_id=data["pathLevelMetadata"]["treeId"], 
            anchor_skill_id=data["pathLevelMetadata"]["anchorSkillId"], 
            index_since_anchor=data["pathLevelMetadata"]["indexSinceAnchorSkill"]
        )


class Practice(UnitLevel):
    """Unit level that represents a practice.
    \nCan be a LEXEME_PRACTICE or a UNIT_PRACTICE."""
    def __init__(
        self, 
        level_id: str, 
        name: str, 
        state: str, 
        total_sessions: int, 
        completed_sessions: int, 
        skill_id: str, 
        type: str, 
        subtype: str, 
        absolute_index: int, 
        has_level_review: bool, 
        is_in_progress_sequence: bool, 
        tree_id: str, 
        anchor_skill_id: str, 
        index_since_anchor: int, 
        skill_ids_list: list[str], 
        spaced_repetition_skill_ids: list[str], 
        prior_srs_in_unit_number: int
    ):
        super().__init__(
            level_id, name, state, total_sessions, completed_sessions, 
            skill_id, type, subtype, absolute_index, has_level_review, 
            is_in_progress_sequence
        )

        self.tree_id = tree_id
        self.anchor_skill_id = anchor_skill_id
        self.index_since_anchor = index_since_anchor
        self.skill_ids_list = skill_ids_list
        self.spaced_repetition_skill_ids = spaced_repetition_skill_ids
        self.prior_srs_in_unit_number = prior_srs_in_unit_number

    @classmethod
    def from_json(cls, data: dict):
        return cls(
            level_id=data["id"], 
            name=data["debugName"], 
            state=data["state"], 
            total_sessions=data["totalSessions"], 
            completed_sessions=data["finishedSessions"], 
            skill_id=data["pathLevelClientData"]["skillIds"][0], # TODO: Test this
            type=data["type"], 
            subtype=data["subtype"], 
            absolute_index=data["absoluteNodeIndex"], 
            has_level_review=data["hasLevelReview"], 
            is_in_progress_sequence=data["isInProgressSequence"], 
            tree_id=data["pathLevelMetadata"]["treeId"], 
            anchor_skill_id=data["pathLevelMetadata"]["anchorSkillId"], 
            index_since_anchor=data["pathLevelMetadata"]["indexSinceAnchorSkill"], 
            skill_ids_list=data["pathLevelClientData"]["skillIds"], 
            spaced_repetition_skill_ids=data["pathLevelClientData"]["spacedRepetitionSkillIds"], 
            prior_srs_in_unit_number=data["pathLevelClientData"]["numPriorSRSInUnit"]
        )


class UnitReview(UnitLevel):
    """Unit level that represents a unit review.
    \nThe last level of a unit."""
    def __init__(
        self, 
        level_id: str, 
        name: str, 
        state: str, 
        total_sessions: int, 
        completed_sessions: int, 
        skill_id: str, 
        type: str, 
        subtype: str, 
        absolute_index: int, 
        has_level_review: bool, 
        is_in_progress_sequence: bool, 
        unit_index: int, 
        anchor_skill_id: str, 
        index_since_anchor: int, 
        skill_ids_list: list[str]
    ):
        super().__init__(
            level_id, name, state, total_sessions, completed_sessions, 
            skill_id, type, subtype, absolute_index, has_level_review, 
            is_in_progress_sequence
        )

        self.unit_index = unit_index
        self.anchor_skill_id = anchor_skill_id
        self.index_since_anchor = index_since_anchor
        self.skill_ids_list = skill_ids_list
    
    @classmethod
    def from_json(cls, data: dict):
        return cls(
            level_id=data["id"], 
            name=data["debugName"], 
            state=data["state"], 
            total_sessions=data["totalSessions"], 
            completed_sessions=data["finishedSessions"], 
            skill_id=data["pathLevelClientData"]["skillIds"][0], # TODO: Test this
            type=data["type"], 
            subtype=data["subtype"], 
            absolute_index=data["absoluteNodeIndex"], 
            has_level_review=data["hasLevelReview"], 
            is_in_progress_sequence=data["isInProgressSequence"], 
            unit_index=data["pathLevelMetadata"]["unitIndex"], 
            anchor_skill_id=data["pathLevelMetadata"]["anchorSkillId"], 
            index_since_anchor=data["pathLevelMetadata"]["indexSinceAnchorSkill"], 
            skill_ids_list=data["pathLevelClientData"]["skillIds"]
        )

