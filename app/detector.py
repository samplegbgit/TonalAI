def detect_tone(text):
    text = text.lower()

    positive_words = ["good", "great", "awesome", "happy"]
    negative_words = ["bad", "sad", "angry", "worst"]

    pos = sum(word in text for word in positive_words)
    neg = sum(word in text for word in negative_words)

    if pos > neg:
        return "Positive"
    elif neg > pos:
        return "Negative"
    return "Neutral"