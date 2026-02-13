from fastapi import APIRouter

from .chat.anthropic import router as anthropic_router
from .chat.openai import router as chat_router
from .chat.openai.models import models
from .embeddings import router as embeddings_router
from .images import images
from mlx_omni_server.utils.logger import logger

api_router = APIRouter()

# Optional routers: some deployments don't have STT deps (e.g. mlx_whisper) installed.
try:
    from .stt import stt as stt_router

    api_router.include_router(stt_router.router)
except Exception as e:
    logger.warning(f"STT router disabled (import failed): {e}")

# Optional routers: some deployments don't have TTS deps (e.g. f5_tts_mlx) installed.
try:
    from .tts import tts as tts_router

    api_router.include_router(tts_router.router)
except Exception as e:
    logger.warning(f"TTS router disabled (import failed): {e}")

api_router.include_router(models.router)
api_router.include_router(images.router)
api_router.include_router(chat_router.router)
api_router.include_router(embeddings_router.router)
api_router.include_router(anthropic_router.router, prefix="/anthropic")
