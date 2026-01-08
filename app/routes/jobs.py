from fastapi import APIRouter,Depends,HTTPException,Response
from models.job import Job
from services.job_service import JobService,get_job_service

router = APIRouter()

@router.get("/jobs")
def get_all_jobs(job_service:JobService = Depends(get_job_service)):
    all_jobs = job_service.get_jobs()
    return all_jobs


@router.get("/jobs/{job_id}")
def get_job(job_id,
            job_service:JobService = Depends(get_job_service)):
    
    try:
        job = job_service.get_job_by_id(job_id)
        return job
    
    except KeyError as ke:
        raise HTTPException(404, str(ke))
    except Exception:
        raise HTTPException(500)
    
    


@router.post("/jobs")
def add_job(job:Job,
            job_service:JobService = Depends(get_job_service)):
    
    try:
        job_service.add_job(job)
        return Response("Created",201)
    
    except KeyError as ke:
        raise HTTPException(400,str(ke))
    
    
    

