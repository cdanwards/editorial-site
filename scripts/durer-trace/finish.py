"""Turn potrace SVG output into a site-ready file: currentColor fill, no
metadata, pixel size, and a credit comment."""
import re, sys
src, dst, credit = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src).read()
s = re.sub(r"<\?xml[^>]*>\s*", "", s)
s = re.sub(r"<!DOCTYPE[^>]*>\s*", "", s)
s = re.sub(r"<metadata>.*?</metadata>\s*", "", s, flags=re.S)
s = s.replace('fill="#000000"', 'fill="currentColor"')
s = re.sub(r'width="([\d.]+)pt"', lambda m: f'width="{round(float(m[1]))}"', s)
s = re.sub(r'height="([\d.]+)pt"', lambda m: f'height="{round(float(m[1]))}"', s)
assert 'fill="currentColor"' in s and "<path" in s
s = re.sub(r'\s+preserveAspectRatio="[^"]*"', "", s)
s = s.replace("<svg ", f"<!-- {credit} -->\n<svg ", 1)
open(dst, "w").write(s)
