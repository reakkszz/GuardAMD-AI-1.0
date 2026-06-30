def calculate_risk(predicted_ph):

    if predicted_ph > 6.5:
        return "LOW"

    elif 6.0 <= predicted_ph <= 6.5:
        return "MEDIUM"

    else:
        return "HIGH"