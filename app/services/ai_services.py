import os
from google import genai
from app.database.database import Database
from dotenv import load_dotenv


class AIService:
    def __init__(self):
        self.db = Database()
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.MODEL_NAME = "gemini-2.5-flash"

    def get_database_info(self):
        db = Database()
        # database1 tablosundaki ürün adı ve fiyatları çekiyoruz
        query = "SELECT name, price FROM products.database1"
        products = db.execute_query(query)
        db.close()
        
        # Ürünleri AI'nın okuyabileceği bir liste haline getiriyoruz
        product_list = ""
        for p in products:
            product_list += f"- Ürün: {p['name']}, Fiyat: {p['price']} TL\n"
        
        return product_list
    
    def generate_response(self, customer_message):
        product_info = self.get_database_info()
        
        prompt = f"""
        Sen zeki bir satış asistanısın. 
        Müşteriden gelen mesajı, eldeki stok listesine göre cevapla.
        
        {product_info}
        
        MÜŞTERİ MESAJI: {customer_message}
        
        TALİMAT: 
        - Ürün varsa fiyatını söyle.
        - Yoksa stok listesinden en yakın benzer ürünü öner.
        - Nazik ol.
        """

        response = self.client.models.generate_content(
            model=self.MODEL_NAME,
            contents=[prompt],  
        )

        # KRİTİK DÜZELTME: Gmail'in beklediği 'body' etiketini ekliyoruz
        return {
            "status": "success",
            "body": response.text  # Zapier artık bu 'body'yi görecek
        }
    
    
    
    
    
    def close(self):
        self.db.close()