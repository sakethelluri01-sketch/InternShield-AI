def analyze_text(text):
    text = text.lower()

    scam_keywords = [
        "registration fee",
        "security deposit",
        "refund after joining",
        "urgent payment",
        "send money",
        "processing fee",
        "upi payment",
        "gift card",
        "bitcoin",
        "crypto payment"
    ]

    found_keywords = []
    reasons = []

    for keyword in scam_keywords:
        if keyword in text:
            found_keywords.append(keyword)

            formatted = keyword.title()
            reasons.append(f"✓ {formatted} detected")

    score = len(found_keywords)

    if score == 0:
        return {
            "status": "SAFE",
            "risk_level": "Low",
            "message": "No strong scam signals detected.",
            "keywords": found_keywords,
            "reasons": ["✓ No suspicious keywords were found."]
        }

    elif score <= 2:
        return {
            "status": "SUSPICIOUS",
            "risk_level": "Medium",
            "message": "Some warning signs detected. Review carefully.",
            "keywords": found_keywords,
            "reasons": reasons
        }

    else:
        return {
            "status": "HIGH RISK",
            "risk_level": "High",
            "message": "Strong scam indicators found!",
            "keywords": found_keywords,
            "reasons": reasons
        }