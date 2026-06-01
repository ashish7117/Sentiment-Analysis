from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import quote
import time
import json
import threading

def twitter(search, stored, no_post):
    search = quote(search)
    login_url = "https://twitter.com/login"
    url = f"https://twitter.com/search?q={search}%20lang%3Aen%20until%3A2023-11-30%20since%3A2023-07-01%20-filter%3Alinks&src=recent_search_click&f=live"

    if no_post > 25:
        no_post = 25

    with sync_playwright() as p:
        page = p.chromium.launch().new_page()
        page.goto(login_url)
        page.wait_for_load_state("networkidle")  # ✅ FIXED
        page.fill("input[name='text']", "Ashishkumar755053@gmail.com")
        page.keyboard.press("Enter")
        page.wait_for_load_state("networkidle")  # ✅ FIXED
        try:
            page.fill('input[name="text"]', "@Ashish__7117")
            page.keyboard.press("Enter")
            page.wait_for_load_state("networkidle")  # ✅ FIXED
            page.fill("input[name='password']", "Ashish@7667")
            page.keyboard.press("Enter")
            page.wait_for_load_state("networkidle")  # ✅ FIXED
        except Exception as e:
            page.fill("input[name='password']", "Ashish@7667")
            page.keyboard.press("Enter")
            page.wait_for_load_state("networkidle")  # ✅ FIXED

        print("Logged in")
        time.sleep(5)
        page.goto(url)
        time.sleep(2)

        for post in range(1, no_post):
            combine = {}
            try:
                page.wait_for_selector('div[data-testid="cellInnerDiv"]:nth-child({})'.format(post), timeout=3000)
                post_text = page.query_selector(f'div[data-testid="cellInnerDiv"]:nth-child({post}) div[data-testid="tweetText"]')
                if post_text is not None:
                    stored.append(tuple(["Twitter", str(post_text.text_content())]))
                page.keyboard.press("PageDown")
                time.sleep(1)
            
            except Exception as e:
                continue
        return stored

# stored = []
# search = "tcs"
# twitter(search, stored)
# print(stored)