#!/usr/bin/env python3
"""Debug script to check actual responses from websites"""

import requests
from bs4 import BeautifulSoup as bs

print("="*60)
print("Testing NAVER Finance Access")
print("="*60)

# Test 1: Naver sector page
sector_url = "https://finance.naver.com/sise/sise_group.nhn?type=upjong"
print(f"\n1. Testing URL: {sector_url}")
try:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    resp = requests.get(sector_url, headers=headers)
    print(f"   Status Code: {resp.status_code}")
    print(f"   Content Length: {len(resp.text)} bytes")

    # Check if there are tables
    page = bs(resp.text, 'html.parser')
    tables = page.find_all('table')
    print(f"   Number of <table> tags found: {len(tables)}")

    if len(resp.text) < 1000:
        print(f"   Response (first 500 chars):\n{resp.text[:500]}")
    else:
        print("   Response looks OK (length > 1000)")

except Exception as e:
    print(f"   Error: {e}")

# Test 2: Naver market sum page
market_url = "http://finance.naver.com/sise/sise_market_sum.nhn"
print(f"\n2. Testing URL: {market_url}")
try:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    resp = requests.get(market_url, headers=headers)
    print(f"   Status Code: {resp.status_code}")
    print(f"   Content Length: {len(resp.text)} bytes")

    # Check if there are tables
    page = bs(resp.text, 'html.parser')
    tables = page.find_all('table')
    print(f"   Number of <table> tags found: {len(tables)}")

    if len(resp.text) < 1000:
        print(f"   Response (first 500 chars):\n{resp.text[:500]}")
    else:
        print("   Response looks OK (length > 1000)")

except Exception as e:
    print(f"   Error: {e}")

# Test 3: KRX access
print("\n" + "="*60)
print("Testing KRX Access")
print("="*60)

krx_otp_url = "http://marketdata.krx.co.kr/contents/COM/GenerateOTP.jspx"
print(f"\n3. Testing URL: {krx_otp_url}")
try:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    params = {
        'name': 'fileDown',
        'filetype': 'csv',
        'url': 'MKD/13/1302/13020401/mkd13020401',
        'market_gubun': 'ALL',
        'gubun': '1',
        'schdate': '20240115',
        'pagePath': '/contents/MKD/13/1302/13020401/MKD13020401.jsp'
    }
    resp = requests.get(krx_otp_url, params=params, headers=headers)
    print(f"   Status Code: {resp.status_code}")
    print(f"   Content Length: {len(resp.text)} bytes")
    print(f"   Response: {resp.text[:200]}")

except Exception as e:
    print(f"   Error: {e}")

print("\n" + "="*60)
print("Conclusion:")
print("="*60)
print("Check if the websites are accessible and returning expected content.")
print("If status codes are 200 but content is different, the website structure")
print("may have changed or access is being blocked/redirected.")
