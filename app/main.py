from fastapi import FastAPI
from routes.users import router as user_router
from routes.jobs import router as job_router

app = FastAPI(title="Job Recommendation API")


app.include_router(user_router)
app.include_router(job_router)

