import requests

# === CONFIGURATION ===
BOT_TOKEN = "YOUR_NEW_TELEGRAM_BOT_TOKEN"  # keep private!
CHAT_ID = "164648623"
URL = "https://www.stwdo.de/en/living-houses-application/current-housing-offers"

# === FUNCTIONS ===
def send_telegram_message(message):
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        requests.post(api_url, data={"chat_id": CHAT_ID, "text": message})
    except Exception as e:
        print("Error sending message:", e)

def check_dorm_availability():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        html = response.text

        # Check if "No results" is present
        if "No results" not in html:
            send_telegram_message("🎉 Dorm available! Check now:\n" + URL)
        else:
            print("No dorms available yet.")
    except Exception as e:
        print("Error checking dorms:", e)

# === MAIN ===
if __name__ == "__main__":
    check_dorm_availability()
