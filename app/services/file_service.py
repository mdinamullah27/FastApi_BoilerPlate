import os
import shutil
from typing import BinaryIO
from uuid import uuid4

class FileService:
    def __init__(self, upload_dir: str = "uploads"):
        self.upload_dir = upload_dir
        os.makedirs(self.upload_dir, exist_ok=True)

    async def save_file(self, file: BinaryIO, filename: str) -> str:
        file_ext = os.path.splitext(filename)[1]
        new_filename = f"{uuid4()}{file_ext}"
        file_path = os.path.join(self.upload_dir, new_filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file, buffer)
            
        return file_path

    def delete_file(self, file_path: str) -> bool:
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False

file_service = FileService()
