from config import LEADS_FILE, BOT_TOKEN, CHAT_ID
from extractor import load_leads
from classifier import clean_leads, add_lead_score
from loader import create_database, save_leads_to_database, export_leads_to_csv
from notifier import build_lead_message, send_telegram_message


def main():
    print("Starting Automated Lead Response System...")

    create_database()

    raw_leads = load_leads(LEADS_FILE)

    clean_data = clean_leads(raw_leads)

    scored_leads = add_lead_score(clean_data)

    save_leads_to_database(scored_leads)

    export_leads_to_csv()

    message = build_lead_message(scored_leads)
    print("\n" + message)

    send_telegram_message(BOT_TOKEN, CHAT_ID, message)

    print("\nProcess completed successfully")


if __name__ == "__main__":
    main()