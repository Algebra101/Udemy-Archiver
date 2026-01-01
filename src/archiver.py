"""Handles transactional ZIP archiving."""
import os, zipfile

class CourseArchiver:
    def __init__(self, zip_path):
        self.zip_path = zip_path
        self.zf = zipfile.ZipFile(zip_path, "a", zipfile.ZIP_DEFLATED, compresslevel=1)

    def add_file(self, file_path, arcname):
        """Adds file to ZIP and deletes temp file after success."""
        self.zf.write(file_path, arcname)
        os.remove(file_path)

    def close(self):
        self.zf.close()
