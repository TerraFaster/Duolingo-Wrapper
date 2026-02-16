import time
import requests

from datetime import datetime

from .account_data import AccountData
from .course import Course
from .metrics import Metrics
from .unit_level import UnitLevel, Lesson, Story, Chest, Practice, UnitReview
from .reward import Reward

from .constants import CHALLENGE_TYPES, LessonSessionType


class User:
    def __init__(
        self, 
        auth_token: str, 
        cookie: str
    ):
        self._auth_token = auth_token.removeprefix("Bearer ")
        self._cookie = cookie

        self._session = requests.Session()
        self._session.headers.update(self._get_session_headers())

        # Get user ID from cookie
        cookie_user_id = None

        if "logged_out_uuid" in cookie:
            cookie_user_id = int(cookie.split("logged_out_uuid=")[1].split(";")[0])

        if cookie_user_id is None:
            raise ValueError("User ID not found")

        # User data
        self.user_id: int = cookie_user_id
        self.user_name: str = None
        self.internal_name: str = None

        self.email: str = None

        self.account_data: AccountData = None

        # XP
        self.total_xp: int = None
        self.xp_goal: int = None
        self.xp_goal_met_today: bool = None
        self.monthly_xp: int = None
        self.weekly_xp: int = None
        # TODO: Find info about xp challenges
        self.xp_challenges: list = None

        # Gems
        self.gems: int = None
        self.lingots: int = None

        # Health
        self.max_health: int = None
        self.health: int = None
        self.unlimited_health: bool = None

        # TODO: Is it health or streak?
        self.last_ressurection: int = None

        # Streak
        self.current_streak_days: int = None
        self.longest_streak_days: int = None
        self.current_streak: dict = None
        self.last_streak: dict = None

        # Course
        self.active_course: Course = None
        self.courses: list[Course] = None

        # Other
        self.invite_url: str = None
        
        # Parse user data
        self.last_raw_data: dict = None
        self._parse_user_data()

    def _get_session_headers(self):
        return {
            "authorization": f"Bearer {self._auth_token}", 
            "cookie": self._cookie, 
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        }

    def get_user_data(self) -> dict:
        resp = self._session.get(f"https://www.duolingo.com/2017-06-30/users/{self.user_id}")
        # resp = self._session.get("https://www.duolingo.com/users/TerraFaster")

        data = resp.json()
        data.pop("experiments")

        self.last_raw_data = data
        return data

    def _parse_user_data(self):
        data = self.get_user_data()

        # User data
        self.user_id = data["id"]
        self.user_name = data["name"]
        self.internal_name = data["username"]

        self.email = data["email"]

        self.account_data = AccountData.from_json(data)

        # XP
        self.total_xp = data["totalXp"]
        self.xp_goal = data["xpGoal"]
        self.xp_goal_met_today = data["xpGoalMetToday"]
        self.monthly_xp = data["monthlyXp"]
        self.weekly_xp = data["weeklyXp"]
        # TODO: Parse xp challenges
        self.xp_challenges = data["xpChallenges"]

        # Gems
        self.gems = data["gemsConfig"]["gems"]
        self.lingots = data["lingots"]

        # Health
        self.max_health = data["health"]["maxHearts"]
        self.health = data["health"]["hearts"]
        self.unlimited_health = data["health"]["unlimitedHeartsAvailable"]

        self.last_ressurection = data["lastResurrectionTimestamp"]

        # Streak
        self.current_streak_days = data["streak"]
        self.longest_streak_days = data["longestStreak"]
        # TODO: Parse current_streak
        self.current_streak = data["streakData"]
        # TODO: Parse last_streak
        self.last_streak = data["lastStreak"]

        # Course
        self.courses = {
            course["id"]: Course.from_json(course)
            for course in data["courses"]
        }

        self.active_course = self.courses[data["currentCourseId"]]

        # Other
        self.invite_url = data["inviteURL"]

    # Hearts
    def remove_heart(self) -> requests.Response:
        resp = self._session.put(
            f"https://www.duolingo.com/2017-06-30/users/{self.user_id}/remove-heart"
        )

        return resp

    def add_heart(self) -> requests.Response:
        return self.complete_training()

    def buy_hearts_refill(self) -> requests.Response:
        return self.buy_item("health_refill", True)

    # Shop
    def buy_item(self, item_name: str, is_free: bool) -> requests.Response:
        payload = {
            "itemName": item_name, 
            "isFree": is_free, 
            "learningLanguage": self.active_course.learning_language
        }

        resp = self._session.post(
            f"https://www.duolingo.com/2017-06-30/users/{self.user_id}/shop-items", 
            json=payload
        )

        return resp

    # Metrics
    def send_metrics(self, *metrics_list) -> requests.Response:
        payload = {
            "metric_updates": [
                {
                    "metric": metrics.name, 
                    "quantity": metrics.quantity
                }
                for metrics in metrics_list
            ], 
            "timestamp": datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z", 
            "timezone": "Europe/Kiev"
        }

        resp = self._session.post(
            f"https://goals-api.duolingo.com/users/{self.user_id}/progress/batch", 
            json=payload
        )

        return resp

    # Reward
    def claim_reward(self, reward_id: str, chest: Chest = None) -> requests.Response:
        payload = {
            "consumed": True, 
            "fromLanguage": self.active_course.from_language, 
            "learningLanguage": self.active_course.learning_language
        }

        if chest is not None:
            payload.update({
                "pathLevelSpecifics": {
                    "anchorSkillId": chest.anchor_skill_id, 
                    "indexSinceAnchorSkill": chest.index_since_anchor, 
                    "treeId": chest.tree_id
                }
            })

        resp = self._session.patch(
            f"https://www.duolingo.com/2017-06-30/users/{self.user_id}/rewards/{reward_id}", 
            json=payload
        )

        return resp

    def get_available_rewards(self) -> list[Reward]:
        user_data = self.get_user_data()
        rewards = [
            {
                **reward, 
                "bundle_id": bundle["id"], 
                "bundle_empty": bundle["empty"], 
                "bundle_type": bundle["rewardBundleType"]
            }
            for bundle in user_data["rewardBundles"]
            for reward in bundle["rewards"]
        ]

        return [Reward.from_json(reward) for reward in rewards]

    # Chest
    def claim_chest(self, chest_reward_id: str, chest: Chest) -> requests.Response:
        return self.claim_reward(chest_reward_id, chest)

    # Unit level session
    def create_level_session(self, level: UnitLevel = None) -> requests.Response:
        # If level is None, then it's a global practice
        if level is None:
            session_type = LessonSessionType.GLOBAL_PRACTICE

        elif isinstance(level, Lesson):
            session_type = LessonSessionType.LESSON

            if level.completed_sessions == level.total_sessions:
                session_type = LessonSessionType.LEXEME_SKILL_LEVEL_PRACTICE

        elif isinstance(level, Practice):
            session_type = LessonSessionType.LEXEME_PRACTICE

        elif isinstance(level, UnitReview):
            session_type = LessonSessionType.UNIT_REVIEW

        else:
            raise ValueError("Invalid level type. Must be Lesson, Practice or UnitReview or None (for global practice).")

        # Payload
        # GLOBAL_PRACTICE has all default keys in payload
        payload = {
            "challengeTypes": CHALLENGE_TYPES, 
            "fromLanguage": self.active_course.from_language, 
            "learningLanguage": self.active_course.learning_language, 
            "type": session_type, 
            "isFinalLevel": False, 
            "shakeToReportEnabled": True, 
            "isV2": True, 
            "juicy": True, 
            "smartTipsVersion": 2, 
            "pathExperiments": []
        }

        # LESSON
        if session_type == LessonSessionType.LESSON:
            level: Lesson = level

            payload.update({
                "isCustomIntroSkill": False, 
                "showGrammarSkillSplash": False, 
                "pathExperiments": [], 
                "isGrammarSkill": False, 
                "skillId": level.skill_id, 
                "levelIndex": level.crown_level_index, # TODO: Test this
                "levelSessionIndex": level.completed_sessions
            })

        # LEXEME_SKILL_LEVEL_PRACTICE
        if session_type == LessonSessionType.LEXEME_SKILL_LEVEL_PRACTICE:
            level: Lesson = level

            payload.update({
                "pathExperiments": [], 
                "skillId": level.skill_id, 
                "levelIndex": level.crown_level_index, # TODO: Test this
                "levelSessionIndex": level.level_session_index
            })

        # LEXEME_PRACTICE
        if session_type == LessonSessionType.LEXEME_PRACTICE:
            level: Practice = level

            payload.update({
                "lexemePracticeType": "practice_level", 
                "skillIds": level.skill_ids_list, 
                "levelSessionIndex": level.completed_sessions
            })

        # UNIT_REVIEW
        if session_type == LessonSessionType.UNIT_REVIEW:
            level: UnitReview = level

            payload.update({
                "skillIds": level.skill_ids_list, 
                "levelSessionIndex": level.completed_sessions
            })

        # Send session creation request
        resp = self._session.post(
            "https://www.duolingo.com/2017-06-30/sessions", 
            json=payload
        )

        return resp

    # Training
    def complete_training(self) -> requests.Response:
        # Create a session for training and use it's response data as payload
        payload = self.create_level_session().json()

        # Send session completion request
        resp = self._session.put(
            f"https://www.duolingo.com/2017-06-30/sessions/{payload['id']}", 
            json=payload
        )

        return resp

    # Unit level
    def complete_unit_level(
        self, 
        level: UnitLevel, 
        lesson_time: int, 
        hearts_lost: int = 0, 
        enable_bonus_points: bool = True, 
        failed: bool = False
    ) -> requests.Response:
        # Level specific data
        path_level_specifics = {}

        if isinstance(level, Lesson):
            path_level_specifics = {
                "skillId": level.skill_id, 
                "crownLevelIndex": level.crown_level_index
            }

        elif isinstance(level, Practice):
            path_level_specifics = {
                "anchorSkillId": level.anchor_skill_id, 
                "indexSinceAnchorSkill": level.index_since_anchor, 
                "treeId": level.tree_id
            }

        elif isinstance(level, UnitReview):
            path_level_specifics = {
                "anchorSkillId": level.anchor_skill_id, 
                "indexSinceAnchorSkill": level.index_since_anchor, 
                "unitIndex": level.unit_index
            }

        else:
            raise ValueError("Invalid level type. Must be Lesson, Practice or UnitReview.")
        
        # Create a session for level and use it's response data as payload
        payload = self.create_level_session(level).json()

        # Other level completion data
        payload.update({
            "pathLevelSpecifics": path_level_specifics, 
            "startTime": int(time.time() - lesson_time), 
            "endTime": int(time.time()), 
            "heartsLeft": hearts_lost, 
            "enableBonusPoints": enable_bonus_points, 
            "failed": failed
        })

        # Send session completion request
        resp = self._session.put(
            f"https://www.duolingo.com/2017-06-30/sessions/{payload['id']}", 
            json=payload
        )

        return resp

    # Story
    def _get_story_data(self, story: Story) -> requests.Response:
        resp = self._session.get(
            f"https://stories.duolingo.com/api2/stories/{story.story_id}"
            "?crowns=3"
            "&debugShowAllChallenges=false"
            "&illustrationFormat=svg"
            "&isDesktop=true"
            "&isLegendaryMode=false"
            "&masterVersion=false"
            "&mode=READ"
            "&supportedElements=ARRANGE,CHALLENGE_PROMPT,DUO_POPUP,FREEFORM_WRITING,"
                "FREEFORM_WRITING_EXAMPLE_RESPONSE,FREEFORM_WRITING_PROMPT,HEADER,"
                "HINT_ONBOARDING,LINE,MATCH,MULTIPLE_CHOICE,POINT_TO_PHRASE,SECTION_HEADER,"
                "SELECT_PHRASE,SENDER_RECEIVER,SUBHEADING,TYPE_TEXT"
            "&type=story"
            f"&_={time.time()}"
        )

        return resp

    def complete_story(
        self, 
        story: Story, 
        lesson_time: int, 
        score: int = None, 
        hints_used: int = 0, 
        modifiers: list = []
    ) -> requests.Response:
        completed_bonus_challenge = False
        has_xp_boost = True
        is_legendary_mode = True
        is_listen_mode_read_option = False

        story_data = self._get_story_data(story).json()
        max_score = 0

        ignore_types = ["HEADER", "LINE", "CHALLENGE_PROMPT"]
        challenge_types = ["MULTIPLE_CHOICE", "ARRANGE", "POINT_TO_PHRASE", "SELECT_PHRASE"]

        for i in story_data["elements"]:
            if i["type"] in ignore_types:
                continue

            max_score += 1

        payload = {
            "awardXp": True, 
            "completedBonusChallenge": completed_bonus_challenge, 
            "dailyRefreshInfo": None, 
            "fromLanguage": self.active_course.from_language, 
            "hasXpBoost": has_xp_boost, 
            "illustrationFormat": "svg", 
            "isFeaturedStoryInPracticeHub": False, 
            "isLegendaryMode": is_legendary_mode, 
            "isListenModeReadOption": is_listen_mode_read_option, 
            "isV2Redo": True, 
            "isV2Story": True, 
            "learningLanguage": self.active_course.learning_language, 
            "masterVersion": False, 
            "maxScore": max_score, 
            "mode": story.mode.upper(), 
            "numHintsUsed": hints_used, 
            "pathLevelSpecifics": {
                "storyId": story.story_id, 
                "mode": story.mode.lower(), 
                "treeId": story.tree_id
            },
            "score": min(max(score, 0), max_score) if score is not None else max_score, 
            "startTime": int(time.time() - lesson_time)
        }

        resp = self._session.post(
            f"https://stories.duolingo.com/api2/stories/{story.story_id}/complete", 
            json=payload
        )

        return resp
