import json
filename = "data.json"

def read():
    with open(filename , "r") as file:
        return json.load(file)
    
def write(data = []):
    with open(filename , "w") as file:
        json.dump(data, file, indent=4)