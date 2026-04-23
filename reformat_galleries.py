import pywikibot
from pywikibot import pagegenerators
import re
import csv
import os


def remove_brackets(text):
    cutoff = text.find(" (")
    if cutoff != -1:
        text = text[:cutoff]
    return text

def main():
    site = pywikibot.Site()

    # Define which pages to look at (e.g., all pages in Category:Example)
    cat = pywikibot.Category(site, "Enemies")
    gen = pagegenerators.CategorizedPageGenerator(category=cat)
    exclude_cat = pywikibot.Category(site, "Category:Bonus Birds")

    plight = ("<!-- This is the old gallery,"
              " please transfer relevant parts to the new one and delete the rest.")

    misc_text = ""

    with open('errors.csv', 'w') as f2:
        writer = csv.writer(f2)
        writer.writerow(["Page name", "Error"])
        i=0
        for page in gen:

            #break after i repeats for testing
            if i > 50:
                break
            #i += 1 # increment before making changes

            title = page.title()
            clean_title = remove_brackets(title)
            pywikibot.output(title)
            if exclude_cat in page.categories():
                pywikibot.output(f"{title} is in excluded category")
                continue

            # Skip all non-info pages
            if page.isRedirectPage() or page.isDisambig() or ("MediaWiki:" in title) or (
                    "Template:" in title or "File:" in page.title()):
                pywikibot.output(f"{title} is non-content page")
                continue

            # --- Declarations ---
            is_champion = True
            has_misc = False
            new_text = page.text
            p_text = "".join(new_text.split()).lower()
            #pywikibot.output(f"lower text:\n {p_text}")

            # --- Test conditions ---
            if plight in new_text:
                pywikibot.output(f"{title}, already has a new gallery")
                continue
            if "|nochamp=y" in p_text:
                is_champion = False
            if "==gallery==" not in p_text:
                writer.writerow([page.title(), "no Gallery section"])
                pywikibot.output(f"{title}, no Gallery section")
                continue

            # --- Remove unwanted lines ---
            new_text = new_text.replace("""<tabber>
|-|
Assets=
<gallery perrow=6 widths=150px heights=150px>""" , "")

            new_text = new_text.replace("""<tabber>
Assets=
<gallery perrow=6 widths=150px heights=150px>""", "")

            # --- Handle Misc ---
            if "|-|misc" in p_text:
                has_misc = True
            pywikibot.output( f"{title} has misc:{has_misc}")

            end_index = new_text.rfind("</tabber>") + len("</tabber>")
            if has_misc: #seperate the misc part if exists
                misc_str = "\n|-|\nMisc."
                misc_index = new_text.rfind(misc_str)
                misc_text = new_text[misc_index:end_index]
                new_text = new_text[:misc_index] + "-->" + new_text[end_index:]

            else:
                misc_text = f"""
|-|
Misc.=
<gallery perrow=6 widths=150 heights=150>
</gallery>
</tabber>"""
                new_text = new_text[:end_index-len("</gallery> </tabber>")] + "-->" + new_text[end_index:]


            #Find the gallery section and insert the new one
            target = "Gallery"
            index = new_text.rfind(target)+len(target)
            if new_text[index+2] == "=":
                insert=f"""
<tabber>
Regular=
<gallery perrow=6 widths=150 heights=150>
ENEMY_{clean_title}_Icon.svg|Turn Order Icon
ENEMY_{title}_Idle.gif|Idle
ENEMY_{title}_Low_Health.gif|Low Health
ENEMY_{title}_Death.gif|Death
ENEMY_{title}_Attack.gif|Attack
</gallery>"""
                if is_champion:
                    insert += f"""
|-|
Champion=
<gallery perrow=6 widths=150 heights=150>
ENEMY {title}_Icon_Champion.svg|Turn Order Icon
ENEMY_{title}_Idle_Champion.gif|Idle
ENEMY_{title}_Low_Health_Champion.gif|Low Health
ENEMY_{title}_Death_Champion.gif|Death
ENEMY_{title}_Attack_Champion.gif|Attack
</gallery>"""

                insert = insert + misc_text + "\n" + plight + "\n"
                new_text = new_text[:index + 3] + insert + new_text[index + 3:]

            if page.text == new_text:
                pywikibot.output(f"Skipping {title}, unchanged")
                writer.writerow([title, "no changed made"])
                continue
            page.text = new_text
            page.save(summary="Adding new gallery.")
            #i += 1 #increment after making changes


if __name__ == "__main__":
    main()
