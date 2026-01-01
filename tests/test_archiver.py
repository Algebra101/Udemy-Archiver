"""Test CourseArchiver ZIP operations."""
import os, zipfile, tempfile
from src.archiver import CourseArchiver

def test_archiver_add_and_close(tmp_path):
    zip_path = tmp_path / "test.zip"
    file_path = tmp_path / "sample.txt"
    file_path.write_text("demo")

    archiver = CourseArchiver(zip_path)
    archiver.add_file(file_path, "sample.txt")
    archiver.close()

    assert zipfile.is_zipfile(zip_path)
    with zipfile.ZipFile(zip_path) as zf:
        assert "sample.txt" in zf.namelist()
