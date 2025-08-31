import re
import socket
import whois
from urllib.parse import urlparse
import datetime

def analyze_url(url):
    """
    Analyzes a URL for common phishing characteristics.
    This is a basic educational tool, not a complete security solution.
    """
    print(f"\n--- Analyzing URL: {url} ---\n")
    results = {
        "suspicious": False,
        "reasons": []
    }

    # 1. Check for IP address in the hostname
    try:
        parsed_url = urlparse(url)
        hostname = parsed_url.hostname
        if hostname and all(part.isdigit() for part in hostname.split('.')):
            results["suspicious"] = True
            results["reasons"].append("URL uses an IP address instead of a domain name. This is highly suspicious.")
    except Exception as e:
        print(f"Error parsing URL: {e}")
        results["reasons"].append("Could not parse the URL.")
        return results

    # 2. Check for suspicious keywords in the path
    suspicious_keywords = ["login", "verify", "account", "update", "secure", "signin"]
    for keyword in suspicious_keywords:
        if keyword in url.lower():
            results["reasons"].append(f"URL contains the keyword '{keyword}', often used in phishing links.")
            # This is a weak indicator, so we don't set suspicious=True just for this

    # 3. Check domain age (requires python-whois: pip install python-whois)
    try:
        domain_info = whois.whois(hostname)
        creation_date = domain_info.creation_date
        if creation_date:
            # Handle if creation_date is a list
            if isinstance(creation_date, list):
                creation_date = creation_date[0]
            
            age = (datetime.datetime.now() - creation_date).days
            if age < 90: # If domain is newer than 3 months
                results["suspicious"] = True
                results["reasons"].append(f"Domain is very new (created {age} days ago). Phishers often use new domains.")
    except Exception as e:
        results["reasons"].append(f"Could not check domain age (WHOIS lookup failed for {hostname}). This can happen with some TLDs or new domains.")

    # 4. Check for long URLs
    if len(url) > 75:
        results["reasons"].append("URL is very long, which can be a tactic to hide the true domain.")

    # 5. Check for @ symbol in the URL (common trick)
    if "@" in parsed_url.netloc:
        results["suspicious"] = True
        results["reasons"].append("URL contains an '@' symbol in the domain part, a common trick to obscure the real domain.")

    return results

if __name__ == "__main__":
    print("--- Phishing URL Analyzer (Educational Tool) ---")
    print("Enter a URL to analyze it for potential phishing signs.")
    
    try:
        while True:
            user_url = input("URL> ")
            if not user_url:
                break
            
            # Add http:// if missing for proper parsing
            if not user_url.startswith(('http://', 'https://')):
                user_url = 'http://' + user_url

            analysis = analyze_url(user_url)
            
            print("\n--- Analysis Report ---")
            if analysis["reasons"]:
                for i, reason in enumerate(analysis["reasons"], 1):
                    print(f"{i}. {reason}")
            else:
                print("No specific suspicious signs detected based on basic checks.")

            if analysis["suspicious"]:
                print("\n[!] VERDICT: This URL is HIGHLY SUSPICIOUS based on the analysis.")
            else:
                print("\n[+] VERDICT: This URL shows some potential warning signs but isn't conclusively malicious. Always be cautious.")
            print("-" * 25)

    except KeyboardInterrupt:
        print("\nExiting analyzer. Stay safe!")

