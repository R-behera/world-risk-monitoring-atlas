from src.app.main import app


def test_title():
    assert app.title == 'World Risk Monitoring Atlas'
