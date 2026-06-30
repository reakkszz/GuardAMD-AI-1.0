def get_recommendation(risk_level):

    if risk_level == "LOW":
        recommendation = "Lakukan monitoring berkala."
        lime_dosage = "0 kg CaO"

    elif risk_level == "MEDIUM":
        recommendation = "Siapkan pengondisian air."
        lime_dosage = "250 kg CaO"

    else:
        recommendation = "Segera lakukan pengapuran."
        lime_dosage = "450 kg CaO"

    return recommendation, lime_dosage