from playwright.sync_api import sync_playwright


with sync_playwright() as  play:

      browser=play.chromium.launch(headless=True)
      print("processing..")
      page=browser.new_page()
      page.goto("https://rabbil.com/",wait_until="networkidle")

      page.pdf(path="page.pdf",format="A4",print_background=True)

      print("completed")

      browser.close()