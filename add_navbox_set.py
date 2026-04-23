import pywikibot
from pywikibot import pagegenerators
import re

def main():
    site = pywikibot.Site()
    # Define which pages to look at (e.g., all pages in Category:Example)
    cat = pywikibot.Category(site, "Category:Consumable Items")
    gen = cat.articles()

    for page in gen:
        if not page.exists():
            continue

        # --- CONDITIONS ---
        # Condition 1: Check if text already exists
        pattern = r'^\| Set =\s*$'

        if (re.search(pattern, page.text, re.MULTILINE)) or not ("| Set =" in page.text):
            pywikibot.output(f"Skipping {page.title()}, item not in set.")
            continue
        if "{{Navbox/Sets}}" in page.text or "{{navbox/Sets}}" in page.text:
            pywikibot.output(f"Skipping {page.title()}, set navbox already exists.")
            continue

        # --- ADD TEXT ---
        text_to_add = "\n{{Navbox/Sets}}"
        page.text += text_to_add
        page.save(summary="Adding navbox to missing pages")

if __name__ == "__main__":
    main()
