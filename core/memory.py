import json

class MemoryStore:
    def __init__(self):
        self.memories = {}

    def load(self):
        with open("data/memories.json") as f:
            self.memories = json.load(f)

    def rewrite(self, key, content, ts, emotion):
        self.memories[key] = {
            "content": content,
            "timestamp": ts,
            "emotion": emotion
        }
        