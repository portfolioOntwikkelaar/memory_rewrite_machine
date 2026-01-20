class BehaviorModel:
    def __init__(self, identity):
        self.identity = identity

    def act(self):
        if self.identity.traits["confidence"] == "high":
            print("Gedrag: initiatief nemend, toekomstgericht")
        else:
            print("Gedrag: defensief, vermijdend")