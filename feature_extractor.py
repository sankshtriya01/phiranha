import re

def url_length(url):
    cnt = len(url)
    return cnt


def count_dots(url):
    cnt = 0
    for char in url:
        if char == ".":
            cnt += 1
    return cnt




def count_dashes(url):
    cnt = 0
    for char in url:
        if char == "-":
            cnt += 1
    return cnt



def https_check(url):
    if url.startswith("https"):
        return 1
    else:
        return 0


def has_ip(url):
    pattern = r"(http[s]?://)?(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"
    if re.search(pattern,url):
        return 1
    else:
        return 0


def count_suspicious_words(url):
    cnt=0
    suspicious_words=["login", "verify", "secure", "update", "bank", "password", "confirm"]
    url_lower=url.lower()
    for word in suspicious_words:
        if word in url_lower:
            cnt+=1
    return cnt

def count_slashes(url):
    cnt=0
    for char in url:
        if char == "/":
            cnt+=1
    return cnt

def count_digits(url):
    cnt=0
    for char in url:
        if char.isdigit():
            cnt+=1
    return cnt

def suspicious_tld(url):
    suspicious_tlds = [
        "xyz", "top", "click", "tk", "ml",
        "ga", "cf", "gq", "work", "loan",
        "win", "download", "zip", "review"
    ]

    url = url.replace("https://", "").replace("http://", "")
    domain= url.split("/")[0]
    tld= domain.split(".")[-1].lower()

    if tld in suspicious_tlds:
        return 1
    else:
        return 0

def uses_shortener(url):
    shortener_dom = [
        "bit.ly", "tinyurl.com", "goo.gl", "ow.ly",
        "is.gd", "t.co", "buff.ly", "rebrand.ly"
    ]
    url = url.lower()

    url = url.replace("https://", "").replace("http://", "")
    domain= url.split("/")[0]

    if domain.startswith("www."):
        domain = domain[4:]

    if domain in shortener_dom:
        return 1
    else:
        return 0


def brand_name_count(url):
    brands = [
        "paypal", "google", "amazon", "microsoft", "apple",
        "facebook", "instagram", "netflix", "github"
    ]

    url_lower = url.lower()
    count = 0

    for brand in brands:
        count += url_lower.count(brand)

    return count


def extract_features(url):
    features={
        "url_length": url_length(url),
        "dot_count": count_dots(url),
        "dash_count": count_dashes(url),
        "https": https_check(url),
        "has_ip": has_ip(url),
        "suspicious_words": count_suspicious_words(url),
        "slash_count": count_slashes(url),
        "digit_count": count_digits(url),
        "suspicious_tld": suspicious_tld(url),
        "uses_shortener": uses_shortener(url),
        "brand_name_count": brand_name_count(url)
    }
    return features
