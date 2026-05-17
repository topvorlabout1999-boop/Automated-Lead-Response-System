import pandas as pd


def load_leads(file_path):
    """
    อ่านข้อมูลลูกค้าจากไฟล์ CSV
    """

    try:
        df = pd.read_csv(file_path)
        print("Leads loaded successfully")
        return df

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return pd.DataFrame()

    except Exception as error:
        print(f"Error loading leads: {error}")
        return pd.DataFrame()