def recommendations_for(reasons, level):
    tips = []
    if level == "High":
        tips.append("Do not click links, pay money, or share personal information until independently verified.")
    elif level == "Medium":
        tips.append("Pause and verify the sender and claim using a trusted, official channel.")
    else:
        tips.append("Continue to use normal caution; automated checks cannot guarantee safety.")
    tips.extend([
        "Do not share passwords, PINs, CVV numbers, or one-time codes.",
        "If the message claims to be from an organization, contact it using details from its official website.",
        "If you already shared financial details, contact your bank or payment provider promptly."
    ])
    return tips
