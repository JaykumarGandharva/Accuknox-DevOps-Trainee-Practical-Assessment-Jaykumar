import requests
import datetime
import logging

# Setup logging
logging.basicConfig(
    filename='app_health.log',
    level=logging.WARNING,
    format='%(asctime)s - %(message)s'
)

def check_app_health(url):
    print("=" * 40)
    print(f"Checking: {url}")
    print(f"Time: {datetime.datetime.now()}")
    print("=" * 40)
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print(f"STATUS: UP — ({response.status_code})")
        else:
            print(f"STATUS: DOWN — ({response.status_code})")
            logging.warning(f"App DOWN: {url} returned {response.status_code}")
    
    except requests.exceptions.Timeout:
        print("STATUS: DOWN — Request timed out")
        logging.warning(f"App DOWN: {url} timed out")
    
    except requests.exceptions.ConnectionError:
        print("STATUS: DOWN — Cannot connect")
        logging.warning(f"App DOWN: {url} connection failed")

if __name__ == "__main__":
    urls = [
        "https://google.com",
        "https://github.com",
        "https://httpstat.us/500"
    ]
    for url in urls:
        check_app_health(url)