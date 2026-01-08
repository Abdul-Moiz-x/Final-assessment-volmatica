from models.user import User

users = {}

class UserService:
    def __init__(self,users:dict):
        self.users = users

    def add_user(self, user:User)->None|KeyError:
        id = str(user.id)

        if id in self.users:
            raise KeyError("ID already exists")

        self.users[id] = user.model_dump()

    def get_users(self):
        return self.users
    

    def get_user_by_id(self,id)-> dict|KeyError:
        
        if id in self.users:
            return self.users[id]
        
        else:
            raise KeyError("User Not Found")
        

def get_user_service():
    return UserService(users)