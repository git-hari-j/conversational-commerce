from langchain_openai import AzureChatOpenAI, ChatOpenAI
from app.core.config import settings

def get_llm():
    if settings.LLM_PROVIDER == "azure_openai":
        return AzureChatOpenAI(
            azure_deployment=settings.LLM_MODEL,
            azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
            api_key=settings.AZURE_OPENAI_API_KEY,
            api_version=settings.AZURE_OPENAI_API_VERSION,
            temperature=0,
            timeout=settings.LLM_TIMEOUT
        )
    else:
        # Fallback or standard OpenAI
        return ChatOpenAI(
            model=settings.LLM_MODEL,
            temperature=0,
            timeout=settings.LLM_TIMEOUT
        )
