from fastapi import APIRouter,Depends,Response,HTTPException
from models.user import User
from services.user_service import UserService,get_user_service

router = APIRouter()

@router.post("/user")
def add_user(user:User,
             user_service:UserService = Depends(get_user_service)):

    try:
        user_service.add_user(user)
        return  Response("Created",201)
    
    except KeyError as ke:
        raise HTTPException(400,str(ke))
    except Exception:
        raise HTTPException(500)
    

@router.get("/users")
def get_users(user_service:UserService = Depends(get_user_service)):
    all_users = user_service.get_users()
    return all_users

@router.get("/users/{id}")
def get_user(id:str,
             user_service:UserService = Depends(get_user_service)):
    
    try:
        resp_user = user_service.get_user_by_id(id)
        return resp_user
    
    except KeyError as ke:
        raise HTTPException(404,str(ke))
    except Exception:
        raise HTTPException(500)