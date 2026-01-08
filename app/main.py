from fastapi import FastAPI
from routes.users import router as user_router

app = FastAPI(title="Job Recommendation API")

# app.include_router(health.router)
# app.include_router(jobs.router, prefix="/jobs")
app.include_router(user_router)