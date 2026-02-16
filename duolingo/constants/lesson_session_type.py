class LessonSessionType:
    # GLOBAL_PRACTICE (training)
    # LESSON (unit lesson)
    # LEXEME_SKILL_LEVEL_PRACTICE (unit lesson practice (re-pass))
    # LEXEME_PRACTICE (unit practice lesson)
    # UNIT_PRACTICE (unit lesson before unit review)
    # UNIT_REVIEW (last unit lesson)
    GLOBAL_PRACTICE = "GLOBAL_PRACTICE"
    """A training session that is not tied to a specific lesson."""

    LESSON = "LESSON"
    """A lesson session for a specific level of a unit.
    \nLevel should have type of 'skill'."""
    LEXEME_SKILL_LEVEL_PRACTICE = "LEXEME_SKILL_LEVEL_PRACTICE"
    """A practice lesson session for a specific level of a unit.
    \nLevel should have type of 'skill'."""

    LEXEME_PRACTICE = "LEXEME_PRACTICE"
    """A practice session for a specific level of a unit.
    \nLevel should have type of 'practice'."""

    UNIT_PRACTICE = "UNIT_PRACTICE"
    """A practice session for a specific level of a unit that is before the unit review.
    \nLevel should have type of 'practice'.
    \nActually is the same as LEXEME_PRACTICE."""

    UNIT_REVIEW = "UNIT_REVIEW"
    """A review session for last level of a unit.
    \nLevel should have type of 'unit_review'."""
