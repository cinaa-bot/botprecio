import requests
from bs4 import BeautifulSoup
import time
from telegram import Bot

# ========================
# CONFIGURACIÓN TELEGRAM
# ========================
TOKEN = "8138155663:AAG4GK0WocShZQGJLVSjoj92VeKzy1BQZcw"
CHAT_ID = None   # Lo detecta automáticamente la primera vez
bot = Bot(token=TOKEN)

# ========================
# URL DEL PRODUCTO
# ========================
URL = "https://diaonline.supermercadosdia.com.ar/heladera-whirlpool-no-frost-340-lts---blanca-725410/p"

# ========================
# FUNCIONES
# ========================
def obtener_chat_id():
    """Obtiene tu chat_id automáticamente del último mensaje enviado al bot"""
    global CHAT_ID
    url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
    resp = requests.get(url).json()
    if resp["ok"] and resp["result"]:
        CHAT_ID = str(resp["result"][-1]["message"]["chat"]["id"])
        print(f"✅ Tu chat_id es: {CHAT_ID}")
    else:
        print("⚠️ No encontré mensajes, mandale un mensaje a tu bot en Telegram y vuelve a ejecutar.")
        CHAT_ID = None

def obtener_precio():
    """Scrapea el precio del producto desde la página y guarda el HTML para debug"""
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(URL, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    # Guardamos el HTML en un archivo para inspeccionarlo
    with open("pagina.html", "w", encoding="utf-8") as f:
        f.write(soup.prettify())

    precio_elem = soup.find("span", {"class": "vtex-product-price-1-x-sellingPriceValue"})
    if precio_elem:
        return precio_elem.text.strip()
    return None

# ========================
# LÓGICA PRINCIPAL
# ========================
if __name__ == "__main__":
    # Detectar chat_id si no está configurado
    if CHAT_ID is None:
        obtener_chat_id()
        if CHAT_ID is None:
            exit("❌ No se pudo obtener chat_id. Escribile un mensaje a tu bot en Telegram y volvé a ejecutar.")
