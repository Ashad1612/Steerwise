"""
Configuration and environment variables
"""

import os
from typing import Optional


class Config:
    """Application configuration"""
    
    # Cloud providers
    AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
    AZURE_REGION = os.getenv("AZURE_REGION", "eastus")
    GCP_REGION = os.getenv("GCP_REGION", "us-central1")
    GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID", "my-project")
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Retry policies
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
    INITIAL_DELAY = float(os.getenv("INITIAL_DELAY", "1.0"))
    MAX_DELAY = float(os.getenv("MAX_DELAY", "30.0"))
    EXPONENTIAL_BASE = float(os.getenv("EXPONENTIAL_BASE", "2.0"))
    
    # Database
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "5432"))
    DB_NAME = os.getenv("DB_NAME", "unified_cloud")
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    
    # Security
    ENABLE_COMPLIANCE_CHECKS = os.getenv("ENABLE_COMPLIANCE_CHECKS", "true").lower() == "true"
    ENABLE_AUDIT_LOGGING = os.getenv("ENABLE_AUDIT_LOGGING", "true").lower() == "true"
    
    @staticmethod
    def get_db_url() -> str:
        """Get database connection URL"""
        return (
            f"postgresql://{Config.DB_USER}:{Config.DB_PASSWORD}@"
            f"{Config.DB_HOST}:{Config.DB_PORT}/{Config.DB_NAME}"
        )


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    LOG_LEVEL = "DEBUG"


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    LOG_LEVEL = "WARNING"
    ENABLE_COMPLIANCE_CHECKS = True
    ENABLE_AUDIT_LOGGING = True


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    LOG_LEVEL = "DEBUG"
    DB_NAME = "unified_cloud_test"


def get_config() -> Config:
    """Get appropriate configuration based on environment"""
    env = os.getenv("ENVIRONMENT", "development").lower()
    
    if env == "production":
        return ProductionConfig()
    elif env == "testing":
        return TestingConfig()
    else:
        return DevelopmentConfig()
