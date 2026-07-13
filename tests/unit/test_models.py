import pytest
from src.sisa.core.model import FileModel

def test_file_model():
    f = FileModel(path="/tmp/a.txt", size=10)
    assert f.path == "/tmp/a.txt"
    assert f.size == 10
