# -*- coding: utf-8 -*-
import requests

proxies = {"http": "http://127.0.0.1:7897", "https": "http://127.0.0.1:7897"}
headers = {"User-Agent": "Mozilla/5.0 (compatible; HW04/1.0)"}

for city in ["Harbin", "Madison,_Wisconsin", "Buenos_Aires", "Los_Angeles", "Hyderabad", "Boston"]:
    url = f"https://en.wikipedia.org/wiki/{city}"
    try:
        r = requests.get(url, proxies=proxies, timeout=30, headers=headers)
        print(city, r.status_code, len(r.text))
    except Exception as e:
        print(city, "ERROR", e)
