# Dürer knot tracing

These scripts made the SVGs in `public/art/durer/` from the National Gallery of Art's open access scans of Albrecht Dürer's six knot woodcuts (NGA objects 6718, 6719, 6721, 6723, 6724 and 6725). Download the full-size JPEGs from the NGA collection site.

For each knot, the scripts produce two pieces: the roundel and the top-left corner ornament.

1. Isolate the pieces. `isolate.py` finds the disc, cuts out the roundel and the corner ornament, clears the printed frame lines, and writes 1-bit PBM files.

   ```bash
   python3 isolate.py <scan.jpg> knot-1-heart out/
   ```

2. Trace each PBM with potrace.

   ```bash
   potrace out/knot-1-heart-roundel.pbm -s -t 8 -a 1.0 -O 0.4 -u 10 -o out/knot-1-heart-roundel.raw.svg
   ```

3. Finish the SVG. `finish.py` sets `fill="currentColor"`, removes potrace's metadata, and adds the credit comment.

   ```bash
   python3 finish.py out/knot-1-heart-roundel.raw.svg public/art/durer/durer-knot-1-heart-roundel.svg "<credit line>"
   ```

Requirements: potrace (`brew install potrace`), Python 3 with Pillow and numpy.

`public/art/durer/preview.html` shows every piece in both site palettes. It's served at `/art/durer/preview.html`.
