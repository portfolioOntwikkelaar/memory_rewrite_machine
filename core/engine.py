from core.memory import MemoryStore
from core.identity import Identity
from core.behavior import BehaviorModel

class SimulationEngine:
    def __init__(self):
        self.memory = MemoryStore()
        self.memory.load()
        self.identity = Identity(self.memory)
        self.behavior = BehaviorModel(self.identity)

    def rewrite_memory(self, key, content, ts, emotion):
        self.memory.rewrite(key, content, ts, emotion)
        self.identity.update()

    def step(self):
        self.behavior.act()

    def show_memories(self):
        for k, v in self.memory.memories.items():
            print(k, v)

   