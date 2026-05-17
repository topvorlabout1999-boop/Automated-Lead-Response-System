def clean_leads(df):
    """
    ทำความสะอาดข้อมูลลูกค้า
    """

    if df.empty:
        return df

    df = df.copy()

    df["budget"] = df["budget"].fillna(0).astype(float)
    df["urgency"] = df["urgency"].fillna("low").str.lower()
    df["interest"] = df["interest"].fillna("Unknown")
    df["message"] = df["message"].fillna("")

    df = df.drop_duplicates(subset=["email"])

    return df


def classify_lead(row):
    """
    จัดกลุ่มลูกค้าเป็น Hot / Warm / Cold
    """

    budget = row["budget"]
    urgency = row["urgency"]
    message = row["message"].lower()

    if budget >= 300 or urgency == "high" or "urgent" in message:
        return "Hot"

    if budget >= 100 or urgency == "medium":
        return "Warm"

    return "Cold"


def add_lead_score(df):
    """
    เพิ่ม column lead_status ลงในข้อมูล
    """

    if df.empty:
        return df

    df = df.copy()
    df["lead_status"] = df.apply(classify_lead, axis=1)

    return df