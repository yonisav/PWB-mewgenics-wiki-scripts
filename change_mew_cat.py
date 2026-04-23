import sys
import pywikibot
from pywikibot import pagegenerators
import re

def main():
    site = pywikibot.Site()
    # Filter pages
    keyword = "File:ENEMY"
    gen = pagegenerators.PrefixingPageGenerator(keyword, site=site)
    i = 1 #for testing, limit the running
    #  Change the category
    for page in gen:
        if page.isRedirectPage():
            continue
        # if i > 10 :
        #     break
        # for cat in page.categories():
        #     pywikibot.output(f"{page.title()} is in {cat.title()}")
        # if page.change_category(old_cat="Cats", new_cat="Audio/Cat_voices"): <-- Bugged POS
        #     pywikibot.output(f"{page.title(with_ns=False)} changed")
        old_text = page.text
        page.text = page.text.replace("[[Category:Cats]]", "[[Category:Audio/Cat_voices]]")
        if page.text != old_text:
            page.save(summary="Moving mews from cats cat")
        else:
            pywikibot.output(f"{page.title(with_ns=False)} wasn't changed")
        i += 1

if __name__ == "__main__":
    main()
