from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("CRIMESPHERE_APP_NAME", "CrimeSphere AI Backend")
    env: str = os.getenv("CRIMESPHERE_ENV", "development")
    host: str = os.getenv("CRIMESPHERE_HOST", "0.0.0.0")
    port: int = int(os.getenv("CRIMESPHERE_PORT", "8000"))
    database_url: str = os.getenv(
        "CRIMESPHERE_DATABASE_URL",
        "sqlite:///./crimesphere.db",
    )
    neo4j_uri: str = os.getenv("CRIMESPHERE_NEO4J_URI", "bolt://localhost:7687")
    neo4j_user: str = os.getenv("CRIMESPHERE_NEO4J_USER", "neo4j")
    neo4j_password: str = os.getenv("CRIMESPHERE_NEO4J_PASSWORD", "crimesphere-neo4j")
    chroma_path: str = os.getenv("CRIMESPHERE_CHROMA_PATH", "./.chroma")
    jwt_secret: str = os.getenv("CRIMESPHERE_JWT_SECRET", "change-me-in-production")
    jwt_algorithm: str = os.getenv("CRIMESPHERE_JWT_ALGORITHM", "HS256")
    access_token_minutes: int = int(os.getenv("CRIMESPHERE_ACCESS_TOKEN_MINUTES", "60"))
    refresh_token_minutes: int = int(os.getenv("CRIMESPHERE_REFRESH_TOKEN_MINUTES", "1440"))
    seed_enabled: bool = os.getenv("CRIMESPHERE_SEED_ENABLED", "true").lower() == "true"


settings = Settings()
