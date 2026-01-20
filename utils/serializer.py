import json

def save(path, data):
    with open(path, "w") as f:
        json.dump(data, f)