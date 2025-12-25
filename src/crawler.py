import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import trafilatura

class PulseCrawler:
    def __init__(self, base_url, max_depth=1):
        self.base_url = base_url
        self.max_depth = max_depth
        self.visited = set()
        self.content_data = []

    def is_valid_internal(self, url):
        """Ensures the crawler stays on the same documentation site."""
        return urlparse(url).netloc == urlparse(self.base_url).netloc

    def crawl(self, url, depth=0):
        if depth > self.max_depth or url in self.visited:
            return
        self.visited.add(url)
        try:
            # Trafilatura is specifically for extracting clean documentation text
            downloaded = trafilatura.fetch_url(url)
            text = trafilatura.extract(downloaded) 
            if text:
                self.content_data.append(text)
            
            # Find more links to follow (Recursive Crawling)
            response = httpx.get(url, follow_redirects=True, timeout=10.0)
            soup = BeautifulSoup(response.text, 'html.parser')
            for link in soup.find_all('a', href=True):
                next_url = urljoin(url, link['href'])
                if self.is_valid_internal(next_url):
                    self.crawl(next_url, depth + 1)
        except Exception: 
            pass

    def get_text(self):
        return "\n".join(self.content_data)