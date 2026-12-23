class AIEmailService:
    def __init__(self, ai_manager):
        self.ai_service = ai_manager

    def handle_incoming_request(self, customer_email_address, email_body):
        """Gmail'den gelen ham veriyi karşılar ve Zapier'in Gmail adımına verilecek paketi hazırlar."""
        ai_reply = self.ai_service.generate_response(email_body)

        return {
            "to": customer_email_address,
            "subject": "Ürün Bilgilendirmesi",
            "body": ai_reply,
        }
