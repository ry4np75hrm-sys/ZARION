
import os
import requests

TOKEN = os.environ.get("BOT_TOKEN")

API = f"https://api.telegram.org/bot{TOKEN}/"

def send_message(chat_id, text, keyboard=None):
    data = {
        "chat_id": chat_id,
        "text": text
    }
    if keyboard:
        data["reply_markup"] = keyboard
    requests.post(API + "sendMessage", json=data)

def keyboard():
    return {
        "keyboard": [
            [{"text": "₿ BTC/USD"}, {"text": "ETH/USD"}],
            [{"text": "EUR/USD"}, {"text": "GBP/USD"}],
            [{"text": "15 վայրկյան"}, {"text": "30 վայրկյան"}],
            [{"text": "1 րոպե"}, {"text": "5 րոպե"}]
        ],
        "resize_keyboard": True
    }

def main():
    offset = 0

    while True:
        try:
            updates = requests.get(
                API + "getUpdates",
                params={"offset": offset, "timeout": 30},
                timeout=35
            ).json()

            for update in updates.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat_id = message.get("chat", {}).get("id")
                text = message.get("text", "")

                if not chat_id:
                    continue

                if text == "/start":
                    send_message(
                        chat_id,
                        "Բարի գալուստ ZERION! 🚀\n\n"
                        "Ընտրիր արժույթը և ժամանակահատվածը։",
                        keyboard()
                    )
                else:
                    send_message(
                        chat_id,
                        "Ընտրությունդ ստացա։\n"
                        "Իրական գների վերլուծությունը դեռ միացված չէ։"
                    )

        except Exception as error:
            print(error)

if __name__ == "__main__":
    main()
