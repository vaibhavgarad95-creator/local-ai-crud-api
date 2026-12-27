
import httpx

from app.core.config import settings


async def ask_ollama(question: str) -> str:
    """
    Send a question to the local Ollama model
    and return its generated response.
    """

    url = f"{settings.OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": settings.OLLAMA_MODEL,
        "messages": [
            {
                "role": "user",
                "content": question,
            }
        ],
        "stream": False,
    }

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()

            result = response.json()

        return result["message"]["content"]

    except httpx.ConnectError:
        raise RuntimeError(
            "Could not connect to Ollama. Make sure Ollama is running."
        )

    except httpx.TimeoutException:
        raise RuntimeError(
            "Ollama request timed out. Please try again."
        )

    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Ollama returned an HTTP error: {exc.response.status_code}"
        )
