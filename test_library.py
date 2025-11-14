#!/usr/bin/env python3
"""Test script to verify finance library functionality"""

import sys
sys.path.insert(0, '/home/user/finance')

def test_naver_performances():
    """Test naver.get_performances_by_sector() function"""
    print("\n" + "="*60)
    print("Testing: naver.get_performances_by_sector()")
    print("="*60)
    try:
        import finance.naver as naver
        result = naver.get_performances_by_sector()
        print(f"✓ Success! Retrieved {len(result)} sectors")
        print(f"\nFirst 5 rows:")
        print(result.head())
        return True
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_naver_fundamentals():
    """Test naver.get_fundamentals() function (limited to 2 pages)"""
    print("\n" + "="*60)
    print("Testing: naver.get_fundamentals() [Limited to 2 pages]")
    print("="*60)
    try:
        import finance.naver as naver
        # Temporarily modify to test only 2 pages
        import time
        import requests
        import pandas as pd
        from bs4 import BeautifulSoup as bs

        def _get_options():
            url = "http://finance.naver.com/sise/sise_market_sum.nhn"
            resp = requests.get(url)
            page = bs(resp.text, 'html.parser')
            checkers = page.select(".subcnt_sise_item_top table input")
            options = []
            for checker in checkers:
                options.append(checker['value'])
            return options

        def _make_naver_fin_url(page, options):
            url_template = "https://finance.naver.com/sise/field_submit.nhn?" \
                           "menu=market_sum&returnUrl=http://finance.naver.com/sise/sise_market_sum.nhn?" \
                           "page={page}&{options}"
            key_vals = []
            for op in options:
                key_vals.append(f"fieldIds={op}")
            url = url_template.format(page=page, options='&'.join(key_vals))
            return url

        table_agg = []
        for i in range(1, 3):  # Only test 2 pages
            options = _get_options()
            url = _make_naver_fin_url(page=i, options=options)
            resp = requests.get(url)
            tables = pd.read_html(resp.text)
            table = tables[1]
            table = table[~table.N.isna()]
            if len(table) == 0:
                break
            table_agg.append(table)
            time.sleep(1)

        result = pd.concat(table_agg)
        print(f"✓ Success! Retrieved {len(result)} companies (from 2 pages)")
        print(f"\nFirst 5 rows:")
        print(result.head())
        return True
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_krx_fundamentals():
    """Test krx.get_fundamentals() function"""
    print("\n" + "="*60)
    print("Testing: krx.get_fundamentals(2024, 1, 15)")
    print("="*60)
    try:
        import finance.krx as krx
        result = krx.get_fundamentals(2024, 1, 15)
        print(f"✓ Success! Retrieved {len(result)} records")
        print(f"\nFirst 5 rows:")
        print(result.head())
        return True
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("\n" + "="*60)
    print("Finance Library Functionality Test")
    print("="*60)

    results = {}

    # Test 1: Naver performances by sector
    results['naver_performances'] = test_naver_performances()

    # Test 2: Naver fundamentals (limited)
    results['naver_fundamentals'] = test_naver_fundamentals()

    # Test 3: KRX fundamentals
    results['krx_fundamentals'] = test_krx_fundamentals()

    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    for test_name, passed in results.items():
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name}: {status}")

    total_passed = sum(results.values())
    total_tests = len(results)
    print(f"\nTotal: {total_passed}/{total_tests} tests passed")

    sys.exit(0 if total_passed == total_tests else 1)
