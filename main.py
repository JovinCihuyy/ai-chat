import os
from dotenv import load_dotenv
import google.generativeai as genai

# Muat variabel lingkungan dari file .env
load_dotenv()

# Konfigurasi kunci API Gemini
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Inisialisasi model, contoh: 'gemini-pro' atau 'gemini-1.5-flash'
model = genai.GenerativeModel('gemini-1.5-flash')

def main():
    """Fungsi utama untuk menjalankan chatbot interaktif."""
    print("🤖 Gemini AI Chat Bot")
    print("Ketik 'exit' untuk keluar\n")

    # Memulai sesi obrolan dengan riwayat kosong
    chat = model.start_chat(history=[])

    while True:
        user_input = input("Anda: ")

        if user_input.lower() == 'exit':
            print("Terima kasih! Sampai jumpa!")
            break

        try:
            # Mengirim input ke sesi obrolan dan mendapatkan respons
            response = chat.send_message(user_input)
            print(f"Gemini: {response.text}\n")
        except Exception as e:
            print(f"Terjadi error: {e}\n")

if __name__ == "__main__":
    main()