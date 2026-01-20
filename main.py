from core.engine import SimulationEngine

engine = SimulationEngine()

while True:
    print("\n1. Toon herinneringen")
    print("2. Herschrijf herinnering")
    print("3. Observeer gedrag")
    print("4. Exit")

    c = input("> ")

    if c == "1":
        engine.show_memories()
    elif c == "2":
        k = input("Memory key: ")
        content = input("Nieuwe inhoud: ")
        ts = int(input("Timestamp: "))
        emotion = float(input("Emotionele lading (-1 tot 1): "))
        engine.rewrite_memory(k, content, ts, emotion)
    elif c == "3":
        engine.step()
    elif c == "4":
        break