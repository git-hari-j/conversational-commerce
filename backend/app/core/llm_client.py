from langchain_openai import AzureChatOpenAI
from app.core.config import settings

def get_llm_client():
    """Initializes and returns the Azure OpenAI client."""
    return AzureChatOpenAI(
        api_key=settings.AZURE_OPENAI_API_KEY,
        azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
        azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT,
        api_version="2024-02-01",
    )
