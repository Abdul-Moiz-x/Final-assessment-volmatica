from models.job import Job

jobs = {}

class JobService:
    def __init__(self,jobs:dict):
        self.jobs = jobs

    def add_job(self, job:Job)-> None|KeyError:
        id = str(job.id)

        if id in self.jobs:
            raise KeyError
        
        self.jobs[id] = job.model_dump()
    
    def get_jobs(self):
        return self.jobs
    

    def get_job_by_id(self,job_id)-> KeyError|dict:

        if job_id  in self.jobs:
            raise self.jobs[job_id] 

        else:
            raise KeyError("Job does not Exist")
    
            


def get_job_service():
    return JobService(jobs)