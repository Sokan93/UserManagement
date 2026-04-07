class User:
    def __init__(self, name, email, password):
        if not name:
            raise ValueError("Name cannot be empty")
        if "@" not in email:
            raise ValueError("Invalid email address")
        self.name = name
        self.__email = email
        self.__password = password

    def get_email(self):
        return self.__email
    
    def login(self):
        print(f"{self.name} has logged in")

    def to_dict(self):
        return {
        "name": self.name,
        "email": self.__email
    }

john = User("John", "not@anemail", "pass123")
print(john.get_email())
john.login()