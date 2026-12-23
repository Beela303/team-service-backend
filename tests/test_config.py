from app.core.config import Settings

def test_postgres_url_is_converted():
    settings = Settings(database_url="postgres://user:pass@localhost/db")

    assert settings.sqlalchemy_database_url == (
        "postgresql+psycopg://user:pass@localhost/db"
    )

def test_postgresql_url_is_converted():
    settings = Settings(database_url="postgresql://user:pass@localhost/db")

    assert settings.sqlalchemy_database_url == (
        "postgresql+psycopg://user:pass@localhost/db"
    )

def test_sqlite_url_remains_unchanged():
    settings = Settings(database_url="sqlite:///./team_service.db")

    assert settings.sqlalchemy_database_url == "sqlite:///./team_service.db"
