import polib

file_en = "Game_en.po"
file_es = "Game_es.po"
file_it = "Game_it.po"

out_en = "out_en.po"
out_es = "out_es.po"
out_it = "out_it.po"

po_en = polib.pofile(file_en)
po_es = polib.pofile(file_es)
po_it = polib.pofile(file_it)

entries = {}

def extract_data(entry, lang):
    """
    Extracts the data from a po file entry and adds it to the entries dictionary.
    """
    context = entry.msgctxt or ""
    key = context.split(",")[-1] if "," in context else entry.msgid
    source_location = entry.occurrences[0][0] if entry.occurrences else ""
    text = entry.msgstr.strip()

    if context not in entries:
        entries[context] = {
            "key": key,
            "source_location": source_location,
            "en": "",
            "es": "",
            "it": ""
        }
    entries[context][lang] = text

for e in po_en:
    extract_data(e, "en")
for e in po_es:
    extract_data(e, "es")
for e in po_it:
    extract_data(e, "it")

def make_po(entries, lang_key):
    """
    Creates the content of a .po file with key as msgid.
    """
    lines = []
    for ctx, data in entries.items():
        lines.append(f"#. Key:\t{data['key']}")
        lines.append(f"#. SourceLocation:\t{data['source_location']}")
        lines.append(f"#: {data['source_location']}")
        lines.append(f'msgctxt "{ctx}"')
        lines.append(f'msgid "{data["key"]}"')
        lines.append(f'msgstr "{data[lang_key]}"')
        lines.append("")
    return "\n".join(lines)

with open(out_en, "w", encoding="utf-8") as f:
    f.write(make_po(entries, "en"))
with open(out_es, "w", encoding="utf-8") as f:
    f.write(make_po(entries, "es"))
with open(out_it, "w", encoding="utf-8") as f:
    f.write(make_po(entries, "it"))

print("Files generated in this same folder!")