import requests
from bs4 import BeautifulSoup
import os

def crawl(output_file, max_entries):
    base_url = "https://www.nytimes.com/international/section/politics"
    collected_titles = []
    page = 1

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    while len(collected_titles) < max_entries:
        if page == 1:
            url = base_url
        else:
            url = f"{base_url}?page={page}"
            
        print(f"Fetching: {url}")
        try:
            response = requests.get(url, timeout=20, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            break
        
        if response.status_code != 200:
            print(f"Failed to fetch page {page}, status {response.status_code}")
            break

        soup = BeautifulSoup(response.text, "html.parser")

        headlines = soup.find_all(["h3", "h2", "h1"], limit=200)

        for tag in headlines:
            title = tag.get_text(strip=True)
            # Filter for NYTimes headlines
            if (title and 
                title not in collected_titles and 
                len(title.split()) > 3 and 
                len(title) > 15 and
                len(title) < 300 and
                not any(skip in title.lower() for skip in ['subscribe', 'log in', 'menu', 'search', 'advertisement', 'times store'])):
                
                collected_titles.append(title)
                print(f"Added: {title}")
                if len(collected_titles) >= max_entries:
                    break

        # Always try next page unless we have enough
        page += 1
        if page > 20:  # Increased from 12 to 20 to get more headlines
            break

    # Writing to file
    with open(output_file, "w", encoding="utf-8") as f:
        for i, title in enumerate(collected_titles, 1):
            f.write(f"{i}\t{title}\n")

    print(f"Collected {len(collected_titles)} news titles and saved to {output_file}")

if __name__ == "__main__":
    crawl("data/nytimes_corpus.txt", 100)