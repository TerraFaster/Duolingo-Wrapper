from duolingo import User, Chest


user = User(
    auth_token="xxxxxx.xxxxxx.xxxxxx", 
    cookie="..."
)

# reward_id is something like "PATH_CHEST-f5a3d96e_b087_3eb0_a6ae_3c203de742f7-2-GEMS"
# You can get it from user.get_available_rewards() method
reward_id = "PATH_CHEST-xxxxxxxx_xxxx_xxxx_xxxx_xxxxxxxxxxxx-x-XXXX"

# chest_data is a dict with data from a unit chest level entry
chest_data = {}


resp = user.claim_chest(
    reward_id, 
    Chest.from_json(chest_data)
)

print(resp.status_code)
print(resp.text)
