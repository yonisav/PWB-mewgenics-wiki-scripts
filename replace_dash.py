import pywikibot
from pywikibot import pagegenerators, textlib
import re




def main(old_text=None, new_text=None):
    site = pywikibot.Site()
    #Filter pages
    gen = site.allpages()
    i=1
    for page in gen:
        pywikibot.output(f"looking at: {page.title()}")
        #if i > 100:
        #    break
        # page = pywikibot.Page(site, 'User:Yosayoran/Sandbox')
        content = textlib.extract_sections(page.text, site)
        modified = False
        new_sections_text = []
        target_titles = ["Notes", "Synergies"]
        for section in content.sections:
            clean_title = section.title.strip('=').strip()
            sect_text = section.content
            if clean_title in target_titles:
                pywikibot.output("Found")
                sect_text = textlib.replaceExcept(
                    sect_text,
                    old_text,
                    new_text,
                    exceptions=['comment', 'math', 'table', 'template', 'code'],  # ignore all that is not plaintext
                    site=site
                )
                if sect_text != section.content:
                    modified = True
            new_sections_text.append(section.title + sect_text)

        if modified:
            page.text = content.header + "".join(new_sections_text) + content.footer
            page.save(summary="Bot: Replacing '-' with ':' in Notes and Synergies")
            i += 1



if __name__ == "__main__":
    main("- ",": ", )
