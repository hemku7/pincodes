import os
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import requests
import re
from collections import Counter


load_dotenv()

API_KEY = os.getenv('GOOGLE_SEARCH_API')
CX_KEY = os.getenv('CX_KEY')

# print(f'API_KEY:  {API_KEY}\nCX_KEY:  {CX_KEY}')

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

def get_pincode(url: str):
    pincodes = set()

    try:
        response = requests.get(url=url, headers=headers)
        response.raise_for_status()  
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return set() 
    
    soup = BeautifulSoup(response.text, 'html.parser')
    foo = soup.get_text()

    pincode_pattern = re.compile(r'\b\d{6}\b')
    pincodes.update(pincode_pattern.findall(foo))

    return pincodes

def get_links(location: str, limit:int = 5):
    links = []
    URL = "https://www.googleapis.com/customsearch/v1"
    query = f"site:codepin.in {location}"
    params = {
        'q': query,
        'key': API_KEY,
        'cx': CX_KEY,
        # 'totalResults': 5
    }

    try:
        response = requests.get(url=URL, params=params)
        response.raise_for_status()  
    except requests.exceptions.RequestException as e:
        print(f"Error fetching Google Custom Search results: {e}")
        return []

    response_json = response.json()
    for i, item in enumerate(response_json.get('items', [])):
        if i > limit-1:
            break
        links.append(item['link'])
    return links


def find_pincode(query: str, limit: int = 5):
    pincodes = set()  
    links = get_links(location=query, limit=limit)
    
    if not links:
        print("No links found.")
        return pincodes

    print("Found links:", links)

    for link in links:
        pincode_set = get_pincode(link)
        pincodes.update(pincode_set)

    return pincodes