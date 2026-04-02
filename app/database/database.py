import mysql.connector
import os
from dotenv import load_dotenv

class Database:
    def __init__(self):
        load_dotenv()
        self.connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
      
        # 'buffered=True' ise "Unread result found" hatasını engeller.
        self.cursor = self.connection.cursor(dictionary=True, buffered=True)

    def execute_query(self, query, params=None):
        try:
            self.cursor.execute(query, params)
            
            # SELECT sorgusu ise verileri çek
            if query.strip().upper().startswith("SELECT"):
                result = self.cursor.fetchall()
                return result
            
            # INSERT/UPDATE/DELETE ise değişiklikleri kaydet
            else:
                self.connection.commit()
                return None
                
        except Exception as e:
            print(f"Veritabanı Hatası: {e}")
            raise e

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()