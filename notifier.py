import requests


def build_lead_message(df):
    """
    สร้างข้อความสรุปสำหรับทีมขาย
    """

    if df.empty:
        return "No new leads found."

    hot_leads = df[df["lead_status"] == "Hot"]
    warm_leads = df[df["lead_status"] == "Warm"]
    cold_leads = df[df["lead_status"] == "Cold"]

    message = f"""
New Lead Summary

Hot Leads: {len(hot_leads)}
Warm Leads: {len(warm_leads)}
Cold Leads: {len(cold_leads)}
Total Leads: {len(df)}
"""

    if not hot_leads.empty:
        message += "\n\nHot Leads to Contact First:\n"

        for _, row in hot_leads.iterrows():
            message += f"""
- {row["name"]}
  Interest: {row["interest"]}
  Budget: ${row["budget"]}
  Phone: {row["phone"]}
"""

    return message.strip()


def send_telegram_message(bot_token, chat_id, message):
    """
    ส่งข้อความเข้า Telegram
    """

    if bot_token == "YOUR_BOT_TOKEN" or chat_id == "YOUR_CHAT_ID":
        print("Telegram config not set. Skipping notification.")
        return

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": message
    }

    try:
        response = requests.post(url, data=payload, timeout=10)
        response.raise_for_status()
        print("Telegram notification sent successfully")

    except requests.exceptions.RequestException as error:
        print(f"Error sending Telegram message: {error}")