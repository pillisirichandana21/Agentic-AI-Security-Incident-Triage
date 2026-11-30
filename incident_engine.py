def analyze_incident(description):

    text = description.lower()

    risk_score = 20
    risk_level = "Low"

    if any(word in text for word in ["phishing", "password", "credential"]):
        risk_score = 80
        risk_level = "High"

    elif any(word in text for word in ["malware", "ransomware", "hacked"]):
        risk_score = 95
        risk_level = "Critical"

    elif any(word in text for word in ["suspicious", "unknown", "unauthorized"]):
        risk_score = 60
        risk_level = "Medium"

    recommended_action = (
        "Monitor the incident and review security logs."
    )

    if risk_level == "High":
        recommended_action = (
            "Block suspicious activity, reset affected passwords "
            "and investigate the incident."
        )

    elif risk_level == "Critical":
        recommended_action = (
            "Isolate affected systems immediately and notify "
            "the security response team."
        )

    elif risk_level == "Medium":
        recommended_action = (
            "Investigate the activity and verify its legitimacy."
        )

    return {
        "incident": description,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "recommended_action": recommended_action
    }
