from bs4 import BeautifulSoup
import json

from scraper_service.iscraper import IScraper, ScraperConfig
from scraper_service.scrape_result import ScrapeResult


class ConfigurableScraper(IScraper):
    def __init__(self, config: ScraperConfig):
        self.config = config

    def scrape(self, url: str, html: str = None) -> ScrapeResult:
        if html is None:
            raise ValueError("HTML must be provided")
        soup = BeautifulSoup(html, "html.parser")
        entities = {}
        metadata = {}

        # Schema.org extraction
        for script in soup.find_all("script", type="application/ld+json"):
            try:
                data = json.loads(script.string or "{}")
                items = data if isinstance(data, list) else [data]
                for item in items:
                    if item.get("@type") == self.config.schema_type or self.config.schema_type in item.get("@type"):
                        for key in self.config.entity_schema_keys:
                            ent = item.get(key)
                            if ent:
                                if isinstance(ent, list):
                                    # entities.extend(ent)
                                    entities[key] = entities.get(key, []) + ent
                                else:
                                    # entities.append(ent)
                                    entities[key] = entities.get(key, []) + [ent]

                        for key in self.config.metadata_keys:
                            val = item.get(key)
                            if val:
                                metadata[key] = val
            except Exception:
                continue

        # Selector extraction
        if not entities:
            found = set()
            for sel in self.config.entity_selectors:
                nodes = soup.select(sel)
                for n in nodes:
                    lis = n.find_all(["li", "p"])
                    if lis:
                        for li in lis:
                            t = li.get_text(separator=" ", strip=True)
                            if t:
                                found.add(t)
                    else:
                        t = n.get_text(separator=" ", strip=True)
                        if t:
                            for line in t.splitlines():
                                if line.strip():
                                    found.add(line.strip())
            entities = list(found)

        original_text = soup.get_text("\n", strip=True)
        return ScrapeResult(original_text=original_text, entities=entities, metadata=metadata)