import pywikibot
from pywikibot import pagegenerators
import re
import csv
import os

def main():
    target_folder = "C:/Users/yosas/Downloads/editor_icons"
    # Check if the directory actually exists
    if not os.path.exists(target_folder):
        pywikibot.output(f"Error: The folder '{target_folder}' was not found.")
        return
    editor_icons:list[str] = []
    for filename in os.listdir(target_folder):
        name, extension = os.path.splitext(filename)
        editor_icons.append(name)

    site = pywikibot.Site()
    # Define which pages to look at (e.g., all pages in Category:Example)
    with open("extra_enemy_infobox_data_fixed_lvl.csv", mode='r', encoding='utf-8') as f, open('errors.csv', 'w') as f2:
        reader = csv.reader(f)
        writer = csv.writer(f2)
        next(reader)  # Skip the header row
        writer.writerow("ID,Error")
        i=0
        for row in reader:

            #break after x repeats for testing
            if i > 90:
                break

            #Check that an icon exists
            if not row[1].lower() in editor_icons:
                pywikibot.output(f"ID:{row[1]} has no editor icon.")
                writer.writerow(f"{row[1].capitalize()}, no editor icon")
                continue

            #look for an appropriate page
            page = pywikibot.Page(site, row[0])
            if not page.exists():
                pywikibot.output(f"Page: {page.title()} not found.")
                continue

            # Skip all non-info pages
            if page.isRedirectPage() or page.isDisambig() or ("MediaWiki:" in page.title()) or (
                    "Template:" in page.title()):
                continue

            # Check if an infobox exists
            p_text = page.text.lower()
            #pywikibot.output(f"lower text:\n {p_text}, no infobox found.")

            # Check if icon already exists
            if "_level_editor.png" in p_text:
                pywikibot.output(f"Skipping {page.title()}, already has editor icon.")
                continue

            if not "<tabber" in p_text:
                pywikibot.output(f"Skipping {page.title()}, no tabber section.")
                writer.writerow(f"{row[1].capitalize()}, no tabber")

            if not "<gallery" in p_text:
                pywikibot.output(f"Skipping {page.title()}, no gallery section.")
                writer.writerow(f"{row[1].capitalize()}, no gallery in tabber")

            if "misc.=" not in p_text:
                target = "</gallery>"
                index = page.text.rfind(target)+len(target)
                insert_misc ="""
|-|
Misc.=
<gallery perrow=6 widths=150px heights=150px>
</gallery>
"""
                page.text = page.text[:index] + insert_misc + page.text[index:]

            # Add the image to the gallery
            new_text, last_line = "", ""
            info_added = False
            for line in page.text.split("\n"):
                line_lower = line.lower()
                new_text += line+"\n"
                #pywikibot.output(f"Text with new info:\n {new_text}\n---\n")
                # Add info only in the misc section
                if not info_added:
                    if "misc.=" in last_line and "<gallery" in line_lower:
                        new_text += f"{row[1].capitalize()}_level_editor.png|Level Editor Sprite\n"
                        # pywikibot.output(f"Text with new info:\n {new_text}")
                        info_added = True
                last_line = line_lower

            if page.text == new_text or not info_added:
                pywikibot.output(f"Skipping {page.title()}, no misc section.")
                continue
            page.text = new_text
            page.save(summary="Adding level editor icons to gallery.")
            #i += 1


if __name__ == "__main__":
    main()
