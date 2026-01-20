class Identity:
    def __init__(self, memory_store):
        self.memory_store = memory_store
        self.traits = {}
        self.update()

    def update(self):
        memories = self.memory_store.memories.values()
        avg_emotion = sum(m["emotion"] for m in memories) / len(memories)
        recent_bias = max(m["timestamp"] for m in memories)

        self.traits["confidence"] = "high" if avg_emotion > 0 else "low"
        self.traits["temporal_focus"] = recent_bias
        