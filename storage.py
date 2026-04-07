import json

from user import User 


def save_user(user):
    data["users"].append(user.to_dict())

with open("users.txt", "r") as file:
    data = file.read()
    print(data)

with open("users.json", "r") as file:
    data = json.load(file)
    print(data)

with open("output.txt", "w") as file:
    file.write(str(data))
