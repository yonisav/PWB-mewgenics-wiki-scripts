import pywikibot
from pywikibot import pagegenerators
import re
import csv

def main():
    site = pywikibot.Site()
    # Define which pages to look at (e.g., all pages in Category:Example)
    with open("extra_enemy_infobox_data_fixed_1.csv", mode='r', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)  # Skip the header row
        i=0
        for row in reader:

            #break after x repeats for testing
            if i > 100:
                break
            #look for an appropriate page
            page = pywikibot.Page(site, row[0])
            if not page.exists():
                pywikibot.output(f"Page: {page.title()} not found.")
                continue

            # Skip all non-info pages
            if page.isRedirectPage() or page.isDisambig() or ("MediaWiki:" in page.title()) or (
                    "Template:" in page.title()):
                continue

            # Make sure the page belongs to a unit category
            is_unit = False
            categories = page.categories()
            for cat in categories:
                #pywikibot.output(f"Category: {cat}, title: {cat.title()}")
                if cat.title() in ["Category:Bosses", "Category:Enemies", "Category:Familiars", "Category:Mini-Bosses",
                            "Category:Objects", "Category:Yosa test"]:
                    is_unit = True
            if not is_unit:
                pywikibot.output(f"Page: {page.title()} not unit.")
                continue

            # Check if an infobox exists
            p_text = page.text.lower()
            #pywikibot.output(f"lower text:\n {p_text}, no infobox found.")
            if not ("{{infobox/" in p_text or "{{miniboss" in p_text or "{{boss" in p_text or "{{enemy" in p_text):
                pywikibot.output(f"Skipping {page.title()}, no infobox found.")
                continue

            # Check if ID already exists
            if "| ID =" in page.text:
                pywikibot.output(f"Skipping {page.title()}, already has ID.")
                continue

            # Add ID and size to infobox
            new_text = ""
            info_added = False
            for line in page.text.split("\n"):
                line_lower = line.lower()
                new_text += line+"\n"
                #pywikibot.output(f"Text with new info:\n {new_text}\n---\n")
                # Add info only once, Need to add this to handle multi-infobox pages. I'll have to add those manually.
                if not info_added:
                    if "{{infobox/" in line_lower or "{{miniboss" in line_lower or "{{boss" in line_lower or "{{enemy" in line_lower:
                        new_text += f"| ID = {row[1]}\n| Size = {row[5]}\n"
                        info_added = True
                        # pywikibot.output(f"Text with new info:\n {new_text}")

            if page.text == new_text:
                pywikibot.output(f"Skipping {page.title()}, this should not happen.")
                continue
            page.text = new_text

            # Add to the appropriate categories:
            j = 2
            cat_type = ""
            while j < 5:
                match j:
                    case 2:
                       cat_type = "Brain"
                    case 3:
                        cat_type = "Decision_weight"
                    case 4:
                        cat_type = "Movement"
                if not row[j]:
                    j += 1
                    continue
                new_cat = pywikibot.Category(site, f'Category:{cat_type}_{row[j]}')
                if new_cat not in categories:
                    page.text += f'[[{new_cat.title()}]]\n'
                j += 1
            page.save(summary="Adding ID, Size and AI categories to unit pages")
            #i += 1


if __name__ == "__main__":
    main()
