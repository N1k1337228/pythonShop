# Берем URL базы данных из настроек (Docker передаст его через .env или environment)
db_url = settings.database_url

# Для Alembic нужен синхронный драйвер.
# Если используем PostgreSQL (asyncpg), меняем на psycopg2
if db_url.startswith("postgresql+asyncpg://"):
    # Явно указываем драйвер psycopg2
    db_url = db_url.replace("postgresql+asyncpg://", "postgresql+psycopg2://")

# Если используем SQLite (aiosqlite), меняем на обычный SQLite
elif db_url.startswith("sqlite+aiosqlite://"):
    db_url = db_url.replace("sqlite+aiosqlite://", "sqlite:///")

config.set_main_option("sqlalchemy.url", db_url)