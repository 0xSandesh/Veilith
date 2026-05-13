from auth.consent import CampaignAuthorization

class MockDB:
    """Simple in-memory DB for token generation"""
    def __init__(self):
        self.store = {}

    def save_auth(self, token, data):
        self.store[token] = data
        with open("auth_token.txt", "w") as f:
            f.write(token)
        print(f"Auth token generated and saved to auth_token.txt")
        print(f"Token: {token}\n")

    def get_auth(self, token):
        return self.store.get(token)

db = MockDB()
auth = CampaignAuthorization(db)
token = auth.create_authorization(
    operator="kali",
    target_domain="localhost",
    scope=["127.0.0.1"],
    expiry_days=7
)
