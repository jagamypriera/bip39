import os
import re
import datetime
from io import open

# This script generates the standalone index.html file.
# It removes script and style tags and replaces them with the file content.

with open('src/index.html', "r", encoding="utf-8") as f:
    page = f.read()

# Script tags
scriptsFinder = re.compile("""<script src="(.*)"></script>""")
scripts = scriptsFinder.findall(page)

for script in scripts:
    filename = os.path.join("src", script)
    with open(filename, "r", encoding="utf-8") as s:
        scriptContent = "<script>%s</script>" % s.read()
    scriptTag = """<script src="%s"></script>""" % script
    page = page.replace(scriptTag, scriptContent)

# Style tags
stylesFinder = re.compile("""<link rel="stylesheet" href="(.*)">""")
styles = stylesFinder.findall(page)

for style in styles:
    filename = os.path.join("src", style)
    with open(filename, "r", encoding="utf-8") as s:
        styleContent = "<style>%s</style>" % s.read()
    styleTag = """<link rel="stylesheet" href="%s">""" % style
    page = page.replace(styleTag, styleContent)

# Write the standalone file directly into index.html
with open('index.html', 'w', encoding="utf-8") as f:
    f.write(page)

print("%s - DONE (built index.html, %.2f MB)" % (datetime.datetime.now(), os.path.getsize('index.html') / (1024 * 1024)))
