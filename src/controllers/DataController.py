from .BaseController import BaseController
from fastapi import FastAPI,APIRouter,Depends,UploadFile
from models import ResponseSignal, ProcessingEnum
from .ProjectController import ProjectController
import re
import os

class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.size_scale = 1024 * 1024  # Convert MB to Bytes
        #print("DataController initialized with settings:"+str(self.app_settings))

    def validate_uploaded_file(self, file: UploadFile):
        #print("Inside validate_uploaded_file"+str(self.app_settings.FILE_ALLOWED_TYPES))
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value

        if file.size> self.app_settings.FILE_MAX_SIZE_MB * self.size_scale:
            return False, ResponseSignal.FILE_SIZE_EXCEEDED.value

        return True, ResponseSignal.FILE_UPLOAD_SUCCESS.value

    def generate_unique_filepath(self, original_file_name: str, project_id:str) -> str:
        random_key=self.generate_random_string()
        project_path=ProjectController().get_project_path(project_id=project_id)
        cleaned_file_name=self.clean_file_name(original_file_name)
        new_file_path=os.path.join(project_path, f"{random_key}_{cleaned_file_name}")
        
        while os.path.exists(new_file_path):
            random_key=self.generate_random_string()
            new_file_path=os.path.join(project_path, f"{random_key}_{cleaned_file_name}")
        return new_file_path,random_key+"_"+cleaned_file_name
        
    
    def clean_file_name(self, original_file_name: str) -> str:
        # Remove any unwanted characters from the filename
        cleaned_file_name = re.sub(r'[^\w.]', '', original_file_name.strip())
        cleaned_file_name=cleaned_file_name.replace(" ","_")
        return cleaned_file_name
        
