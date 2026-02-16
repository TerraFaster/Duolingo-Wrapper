class RewardItem:
    def __init__(
        self, 
        item_id: str, 
        type: str, 
        quantity: int
    ):
        self.item_id = item_id
        self.type = type
        self.quantity = quantity

    def to_dict(self) -> dict:
        return {
            "item_id": self.item_id, 
            "type": self.type, 
            "quantity": self.quantity
        }

    def __str__(self):
        return f"<RewardItem {self.item_id} x{self.quantity}, {self.type}>"
    
    def __repr__(self):
        return str(self)
