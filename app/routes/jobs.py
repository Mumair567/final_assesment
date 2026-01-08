from fastapi import APIRouter, HTTPException
import asyncio
from app.store.memory import jobs_seed
from app.models.job import JobCreate


Job_router = APIRouter(prefix="/jobs",tags=["Job"])


@Job_router.post("/")

def jobs_post(JobRequest: JobCreate):
    new_job={
        "name":JobRequest.name,
        "description":JobRequest.description,
        "industry"  : JobRequest.industry,
        "keywords" : JobRequest.keywords

    }
    jobs_seed.append(new_job)

    return{
        "name": new_job["name"],
        "description":new_job["description"],
        "industry": new_job["industry"],
        "keywords": new_job["keywords"]
    }

@Job_router.get("/")
def all_jobs():
    
    try:
        return jobs_seed
    
    except Exception:
        raise HTTPException(status_code=500,detail="Internal Server Error")
    
# Job by id 

@Job_router.get("/{job_id}")

def job_by_id(id:int):
    
    try:
        for idd in jobs_seed:
            if idd["id"] == id:
                return idd
            
    except Exception:
        raise HTTPException(status_code=404,detail="user not found")
    except Exception:
        raise HTTPException(status_code=500,detail="Internal Server Error")
    



