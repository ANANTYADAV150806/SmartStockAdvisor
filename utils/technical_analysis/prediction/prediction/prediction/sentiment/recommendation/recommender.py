def recommend(
        sentiment_score,
        rsi,
        prediction_growth):

    score = 0

    if sentiment_score > 0.6:
        score += 1

    if rsi < 70:
        score += 1

    if prediction_growth > 0:
        score += 1

    if score >= 2:
        return "BUY"

    elif score == 1:
        return "HOLD"

    else:
        return "SELL"
    