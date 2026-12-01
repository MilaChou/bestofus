import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from database import Base, get_session
from main import app

test_engine = create_engine("sqlite:///./test.db", connect_args={"check_same_thread": False})


def get_test_session():
    with Session(test_engine) as session:
        yield session


@pytest.fixture
def client():
    Base.metadata.create_all(test_engine)
    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()
    Base.metadata.drop_all(test_engine)