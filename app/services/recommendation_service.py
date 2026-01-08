from services.job_service import get_job_service,JobService
from services.user_service import get_user_service,UserService
from fastapi import Depends


class RecommendationService:
    def __init__(self):
        pass
    
    def set_repos(self,
                  user_service:UserService = Depends(get_user_service),
                  job_service:JobService = Depends(get_job_service)):
        
        self.user_service = user_service
        self.job_service = job_service


    def get_jobs_by_industry(self,industry):
        
        relevant_jobs = {job for job in self.user_service.users.values() if job["industry"] == industry}
        if relevant_jobs:
            return relevant_jobs
        else:
            return None


def get_recom_service():
    return RecommendationService()