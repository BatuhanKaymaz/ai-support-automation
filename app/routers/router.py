from fastapi import APIRouter
from app.schemas.email_schema import EmailRequest
from app.services.ai_email_service import AIEmailService
from app.services.ai_services import AIService


router = APIRouter()

# Nesneleri ayağa kaldırıyoruz
ai_manager = AIService()
email_service = AIEmailService(ai_manager)

@router.post("/ask")
def ask_question_email(request: EmailRequest):

    print("--- YENİ İSTEK GELDİ ---")
    print(f"Müşteri: {request.customer_email}")
    
    try:
        result = email_service.handle_incoming_request(
            customer_email_address = request.customer_email,
            email_body = request.email_content
        )
        print("--- İŞLEM BAŞARILI ---")
        return result
    except Exception as e:
        # HATA BURADA TERMİNALE YAZILACAK
        print("\n!!! HATA OLUŞTU !!!")
        import traceback
        traceback.print_exc() 
        return {"status": "error", "message": str(e)}
