from pydantic import BaseModel



class EmailRequest(BaseModel):
    
    """
    Bu sınıf, dış dünyadan (Zapier/Postman) gelen 
    JSON paketinin içindeki anahtarları (key) belirler.
    """
    customer_email: str  # Bu veri resmindeki 'customer_email_address'e gidecek
    email_content: str   # Bu veri resmindeki 'email_body'ye gidecek