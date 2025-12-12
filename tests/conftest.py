import pytest
from config.config import Config
from utils.api_client import APIClient
from utils.file_reader import read_json_file

@pytest.fixture(scope="session")
def api_client():
    return APIClient(Config.BASE_URL)

@pytest.fixture
def load_feedback_payload():
    return read_json_file("data/feedback_payload.json")