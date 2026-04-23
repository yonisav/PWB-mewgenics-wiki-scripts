import pywikibot
from pywikibot import pagegenerators
import re

def main():
    site = pywikibot.Site()
    # Filter pages
    #cat = pywikibot.Category(site, "Category:WeatherTest")
    gen = site.allpages()
    for page in gen:
        # if not page.exists():
        #     pywikibot.output(f"page {page.title()} not found.")
        #     continue

        # --- Conditions ---
        pattern = r"\[\[Pickups#(.*?)\|\s*([^\]]+)\]\]"
        a = re.findall(pattern, page.text, re.MULTILINE)
        if not a:
            pywikibot.output(f"Skipping {page.title()}, no pickups found.")
            continue

        # --- Replace ---
        replacement = r"{{Object|\1|\2}}"
        page.text = re.sub(pattern, replacement, page.text)

        page.save(summary="Switching pickups to template")

if __name__ == "__main__":
    main()
