from pydantic_settings import BaseSettings
import os

# Build a robust path to the .env file, assuming it's in the 'backend' directory
# __file__ is backend/app/core/config.py
# os.path.dirname(__file__) is backend/app/core
# os.path.dirname(os.path.dirname(os.path.dirname(__file__))) is backend/
env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env')

class Settings(BaseSettings):
    AZURE_OPENAI_API_KEY: str
    AZURE_OPENAI_ENDPOINT: str
    AZURE_OPENAI_DEPLOYMENT: str
    WEBSITES: str = ""

    class Config:
        env_file = env_path
        env_file_encoding = 'utf-8'

settings = Settings()
