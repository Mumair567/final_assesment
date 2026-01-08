from fastapi import APIRouter, HTTPException
from app.store.memory import users_seed
from app.models.user import UserCreate,User


user_router = APIRouter(prefix="/users",tags=["User"])

@user_router.post("/")
async def create_user(user_info:UserCreate):
    try:
        new_user={
            "name":user_info.name,
            "description" : user_info.description,
            "industry"    : user_info.industry,
            "keywords"    :  user_info.keywords
            }
    except Exception:
        raise HTTPException (status_code=500, detail="Internal server Error ")
    users_seed.append(new_user)
    return{
        "name": new_user["name"],
        "description": new_user["description"],
        "industry": new_user["industry"],
        "keywords":new_user["keywords"]
    }
# all users 

@user_router.get("/")

async def all_user():
    try:
        return await users_seed
    
    except Exception:
        raise HTTPException(status_code=404,detail="Users Not found")
    
@user_router.get("/{user_id}")
async def user_id(id:int):

    try:
        for user_id in users_seed:

            if user_id["id"] == id:
                return user_id
            
    except Exception:
        raise HTTPException(status_code=404,detail="user not found ")
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")
    

@user_router.get("/{user_id}/recommendation")

def job_recommendation(id:int):