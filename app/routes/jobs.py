from fastapi import APIRouter, HTTPException
import asyncio
from app.store.memory import jobs_seed


Job_router = APIRouter(prefix="/jobs",tags=["Job"])


# @Job_router.post("/")

# def jobs_post()

@Job_router.get("/Jobs")
def all_jobs():
    
    try:
        return jobs_seed
    
    except Exception:
        raise HTTPException(status_code=500,detail="Internal Server Error")
    
# Job by id 

@Job_router.get("/{job_id}")

async def job_by_id(id:int)->int:
    try:
        for id in jobs_seed:
            if id["id"] == id:
                return id
    except Exception:
        raise HTTPException(status_code=404,detail="user not found")
    except Exception:
        raise HTTPException(status_code=500,detail="Internal Server Error")
