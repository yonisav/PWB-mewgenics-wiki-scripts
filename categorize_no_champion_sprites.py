import pywikibot
from pywikibot import pagegenerators
import re

def main():
    site = pywikibot.Site()
    # Define which pages to look at (e.g., all pages in Category:Example)
    cat = pywikibot.Category(site, "Category:Enemies")
    gen = cat.articles()

    i = 0
    for page in gen:
        if i > 200: #limit for testing
            break
        #skip things that might have enemies category but aren't
        if page.isRedirectPage() or page.isDisambig() or ("MediaWiki:" in page.title()) or ("Template:" in page.title()):
            continue
        # Check if the page is already categorized
        if "[[Category:Missing Champion Sprite]]" in page.text or "|NoChamp = y" in page.text:
            continue

        # Check if champion sprite exists
        image_title = f"File:ENEMY {page.title()} Champion.png"
        image_page = pywikibot.Page(site, image_title)
        pywikibot.output(f"looking for image: {image_title}")
        if not image_page.exists():
            text_to_add = "\n[[Category:Missing Champion Sprite]]"
            page.text += text_to_add
            page.save(summary="Categorizing all the enemies with missing champion sprites")
            i += 1


if __name__ == "__main__":
    main()
