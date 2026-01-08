from fastapi import FastAPI
from app.routes.jobs import Job_router
from app.routes.users import user_router
from app.routes.health import router
app = FastAPI(title="Job Recommendation API")


app.include_router(Job_router)
app.include_router(user_router)
app.include_router(router)