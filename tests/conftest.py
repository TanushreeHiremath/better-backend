import pytest
from app import create_app
from app.extensions import db as _db
from app.models import Task

@pytest.fixture(scope="session")
def app():
    config = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
    }
    app = create_app(config)
    with app.app_context():
        _db.create_all()
        # insert a sample task that tests can use
        t = Task(title="Sample Task")
        _db.session.add(t)
        _db.session.commit()
    yield app

@pytest.fixture(scope="function")
def client(app):
    return app.test_client()

@pytest.fixture(scope="function")
def db(app):
    with app.app_context():
        yield _db
        # cleanup after each test
        for tbl in reversed(_db.metadata.sorted_tables):
            _db.session.execute(tbl.delete())
        _db.session.commit()
