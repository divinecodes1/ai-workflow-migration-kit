import os

os.environ["APP_ENV"] = "test"
os.environ["APP_API_AUTH_ENABLED"] = "false"
os.environ["APP_DATABASE_URL"] = "sqlite+aiosqlite:///./test.db"
