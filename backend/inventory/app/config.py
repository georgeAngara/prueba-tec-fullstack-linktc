import os
class Settings:
    PRODUCTS_BASE_URL: str = os.getenv("PRODUCTS_BASE_URL", "http://products:8000")
    INTERNAL_API_KEY: str = os.getenv("INTERNAL_API_KEY", "super-secret-internal-key")
    DB_HOST: str = os.getenv("DB_HOST", "inventory-db")
    DB_PORT: str = os.getenv("DB_PORT", "5432")
    DB_USER: str = os.getenv("DB_USER", "postgres")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "postgres")
    DB_NAME: str = os.getenv("DB_NAME", "inventory")
    @property
    def database_url(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
settings = Settings()
