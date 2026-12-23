from datetime import date
from scraper import run

if __name__ == "__main__":
    today = date.today()
    run(today, today, headless=True, resume=False, delay=0.1)
