class AccountData:
    def __init__(
        self, 
        user_id: int, 
        user_name: str, 
        internal_name: str, 
        email: str, 
        creation_date: int, 
        time_zone: str, 
        session_count: int, 
        has_plus: bool, 
        plus_status: str, 
        subscriber_level: str, 
        subscription_configs: list[dict], 
        google_id: str, 
        has_phone_number: bool, 
        email_verified: bool, 
        email_pass: bool, 
        has_recent_activity: bool, 
        invite_url: str, 
        payment_methods: list, 
    ):
        self.user_id = user_id
        self.user_name = user_name
        self.internal_name = internal_name
        self.email = email

        self.creation_date = creation_date
        self.time_zone = time_zone

        self.session_count = session_count

        self.has_plus = has_plus
        self.plus_status = plus_status
        self.subscriber_level = subscriber_level

        self.subscription_configs = subscription_configs

        self.google_id = google_id

        self.has_phone_number = has_phone_number
        self.email_verified = email_verified
        self.email_pass = email_pass

        self.has_recent_activity = has_recent_activity

        self.invite_url = invite_url

        self.payment_methods = payment_methods

    @classmethod
    def from_json(cls, data: dict):
        return cls(
            user_id=data["id"], 
            user_name=data["name"], 
            internal_name=data["username"], 
            email=data["email"], 
            creation_date=data["creationDate"], 
            time_zone=data["timezone"], 
            session_count=data["sessionCount"], 
            has_plus=data["hasPlus"], 
            plus_status=data["plusStatus"], 
            subscriber_level=data["subscriberLevel"], 
            subscription_configs=data["subscriptionConfigs"], 
            google_id=data["googleId"], 
            has_phone_number=data["hasPhoneNumber"], 
            email_verified=data["emailVerified"], 
            email_pass=data["emailPass"], 
            has_recent_activity=data["hasRecentActivity15"], 
            invite_url=data["inviteURL"], 
            payment_methods=data["paymentMethods"]
        )
