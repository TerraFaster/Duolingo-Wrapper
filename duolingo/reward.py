from .reward_item import RewardItem


class Reward:
    def __init__(
        self, 
        reward_id: str, 
        bundle_id: str, 
        reward_type: str, 
        bundle_type: str, 
        items: list[RewardItem], 
        consumed: bool, 
        empty: bool, 
    ):
        self.reward_id = reward_id
        self.bundle_id = bundle_id
        self.reward_type = reward_type
        self.bundle_type = bundle_type
        self.items = items
        self.consumed = consumed
        self.empty = empty

    @classmethod
    def from_json(cls, data: dict):
        items = []

        # Parse currency
        if "currency" in data:
            items.append(RewardItem(
                item_id=data["currency"], 
                type="currency", 
                quantity=data["amount"]
            ))

        # Parse item
        if "itemId" in data:
            items.append(RewardItem(
                item_id=data["itemId"], 
                type="item", 
                quantity=1
            ))

        # Parse multiple items
        if "items" in data:
            items.extend([
                RewardItem(
                    item_id=item["itemType"], 
                    type="currency" if item["itemType"] == "GEM" else "item", 
                    quantity=item["count"]
                )
                for item in data["items"]
            ])

        return cls(
            reward_id=data["id"], 
            bundle_id=data["bundle_id"], 
            reward_type=data["rewardType"], 
            bundle_type=data["bundle_type"], 
            items=items, 
            consumed=data["consumed"], 
            empty=data["bundle_empty"]
        )

    def to_dict(self) -> dict:
        return {
            "reward_id": self.reward_id, 
            "bundle_id": self.bundle_id, 
            "reward_type": self.reward_type, 
            "bundle_type": self.bundle_type, 
            "items": [item.to_dict() for item in self.items], 
            "consumed": self.consumed, 
            "empty": self.empty
        }

    def __str__(self):
        return f"<Reward {self.reward_id}, {self.bundle_type}>"
    
    def __repr__(self):
        return str(self)
