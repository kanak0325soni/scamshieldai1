import re
from modules.risk import make_result

PATTERNS = [
    (r"\b(urgent|immediately|act now|within 24 hours|final warning)\b",
     "Uses urgency or pressure to make you act quickly."),
    (r"\b(won|winner|prize|lottery|free reward|gift card)\b",
     "Promises an unexpected prize or reward."),
    (r"\b(otp|one[- ]time password|pin|password|cvv)\b",
     "Mentions sensitive authentication or banking information."),
    (r"\b(processing fee|registration fee|pay .* fee|advance payment)\b",
     "Requests an upfront or processing payment."),
    (r"\b(account (will be|has been) (blocked|suspended)|verify your account)\b",
     "Uses an account-warning or verification theme."),
    (r"\b(click here|tap here|claim now|login here)\b",
     "Pressures the reader to click or follow an action link."),
    (r"\b(job offer|work from home|guaranteed income|earn .* daily)\b",
     "Contains an employment or income claim that should be independently verified.")
]

def analyze_text(text):
    lower = text.lower()
    reasons = [description for pattern, description in PATTERNS if re.search(pattern, lower)]
    urls = re.findall(r"https?://\S+|www\.\S+", text, flags=re.I)
    if urls:
        reasons.append("Contains a web link. Check the destination independently before opening it.")
    if len(text) > 1200:
        reasons.append("The submitted content is unusually long; review the full context and sender.")
    return make_result(reasons, base_score=5)
