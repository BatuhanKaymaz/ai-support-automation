import logging

from fastapi import APIRouter, HTTPException

from app.schemas.email_schema import EmailRequest
from app.services.ai_email_service import AIEmailService
from app.services.ai_services import AIService

logger = logging.getLogger("support")
router = APIRouter()

# Nesneler hafiftir; veritabanı ve Gemini bağlantıları ilk istekte kurulur.
ai_manager = AIService()
email_service = AIEmailService(ai_manager)


@router.post("/ask")
def ask_question_email(request: EmailRequest):
    logger.info("Yeni istek: %s", request.customer_email)
    try:
        return email_service.handle_incoming_request(
            customer_email_address=request.customer_email,
            email_body=request.email_content,
        )
    except Exception:
        # Ayrıntı yalnızca sunucu günlüğüne yazılır; istemciye iç hata bilgisi verilmez.
        logger.exception("Yanıt üretilemedi")
        raise HTTPException(status_code=500, detail="Yanıt şu anda üretilemiyor. Lütfen tekrar deneyin.")
