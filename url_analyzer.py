from urllib.parse import urlparse
import re
from modules.risk import make_result

def analyze_url(raw_url):
    value = raw_url.strip()
    candidate = value if "://" in value else "https://" + value
    parsed = urlparse(candidate)
    host = (parsed.hostname or "").lower()
    reasons = []

    if not host or "." not in host:
        reasons.append("The address does not look like a complete, conventional domain name.")
    if parsed.scheme != "https":
        reasons.append("The URL does not use HTTPS. This is a warning sign, though HTTPS alone does not prove safety.")
    if len(value) > 75:
        reasons.append("The URL is unusually long.")
    if "@" in value:
        reasons.append("The URL contains an @ symbol, which can make the destination confusing.")
    if re.search(r"\d{1,3}(?:\.\d{1,3}){3}", host):
        reasons.append("The hostname appears to use an IP address instead of a normal domain name.")
    if host.count("-") >= 2:
        reasons.append("The domain contains several hyphens; verify that it belongs to the claimed organization.")
    if host.startswith("xn--") or ".xn--" in host:
        reasons.append("The domain uses encoded international characters; check carefully for look-alike characters.")
    if len(host.split(".")) >= 5:
        reasons.append("The hostname has many subdomain levels. Check the actual registered domain.")
    if not reasons:
        reasons.append("No basic URL warning signs were detected. This does not establish that the website is trustworthy.")
        return {"risk_score": 12, "risk_level": "Low", "reasons": reasons}
    return make_result(reasons, base_score=8)
