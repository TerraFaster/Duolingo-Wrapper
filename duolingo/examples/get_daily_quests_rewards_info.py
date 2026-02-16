import json

from duolingo import User
from constants import RewardBundleType


EXPORT_REWARDS = False

user = User(
    auth_token="xxxxxx.xxxxxx.xxxxxx", 
    cookie="..."
)

# Get available rewards
rewards = user.get_available_rewards()

if EXPORT_REWARDS:
    with open("rewards.json", "w", encoding="utf") as f:
        json.dump([reward.to_dict() for reward in rewards], f, ensure_ascii=False, indent=4)

for reward in rewards:
    if reward.bundle_type in RewardBundleType.DAILY_QUEST_TYPES:
        print(reward.items)
