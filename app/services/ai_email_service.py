from app.services.ai_services import AIService # Müdür class'ını çağırıyoruz

class AIEmailService:
    def __init__(self, ai_manager):
        self.ai_service = ai_manager # Müdür class'ından bir örnek oluşturuyoruz

    def handle_incoming_request(self, customer_email_address, email_body):
        """
        Gmail'den gelen ham veriyi burası karşılar.
        """
        print(f"Gelen Mail: {customer_email_address}")
        
      
        ai_reply = self.ai_service.generate_response(email_body)
        
        # 2. Hazırlanan cevabı paketle
        return {
            "to": customer_email_address,
            "subject": "Ürün Bilgilendirmesi",
            "body": ai_reply
        }