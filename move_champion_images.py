import sys
import pywikibot
from pywikibot import pagegenerators
import re

def main():
    old_title = ""
    new_title = ""
    site = pywikibot.Site()
    # Filter pages
    keyword = "File:ENEMY_Champion_"
    gen = pagegenerators.PrefixingPageGenerator(keyword, site=site)
    i = 0 #for testing, limit the running
    #  Move (rename) the pages
    for page in gen:
        if page.isRedirectPage():
            continue
        if i > 200 :
            break
        old_title = page.title(with_ns=False)
        pywikibot.output(old_title)
        new_title = re.sub(r'ENEMY Champion (.*)\.(.*)', r'ENEMY \1 Champion.\2', old_title)
        pywikibot.output(new_title)
        if new_title != old_title:
            pywikibot.output(f"Moving {old_title} to {new_title}")
            page.move(f"File:{new_title}", reason="Switching champion images to the new format")
            i += 1



if __name__ == "__main__":
    main()
