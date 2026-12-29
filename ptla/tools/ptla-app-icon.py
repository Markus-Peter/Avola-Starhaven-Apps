#!/usr/bin/env python3
"""Draws PTLA's app icon (start menu, dock, window title) from the logo template:

  tools/ptla-app-icon.py [ACCENT] [OUTER]     → data/io.github.markuspeter.PTLA.svg

The logo as in the window, in red (Markus 2026-12-28, version C). What differs from the logo:
the halo fades out inside the picture (in the logo it is cut off at the top), the edge is a little tighter, the
small shadows are gone, and the white arch has a fine dark edge, so that it can be seen in light mode too.
The colour is fixed: it does not follow the theme."""
import re
import sys
from pathlib import Path

ACCENT = sys.argv[1] if len(sys.argv) > 1 else "#E5383B"
OUTER = sys.argv[2] if len(sys.argv) > 2 else "#F2F2F2"
data = Path(__file__).resolve().parent.parent / "data"
acc = [int(ACCENT[i:i + 2], 16) for i in (1, 3, 5)]


def once(text, old, new):
    assert text.count(old) == 1, f"the template changed: {old}"
    return text.replace(old, new)


svg = (data / "logo/ptla-logo-template.svg").read_text()
svg = once(svg, 'viewBox="0 0 512 512" width="512" height="512">', 'viewBox="26 36 460 460" width="128" height="128">\n'
           "<!-- PTLA's app icon, made by tools/ptla-app-icon.py – don't edit by hand. All drawings are our own. -->\n")
svg = once(svg, '<ellipse cx="256" cy="190" rx="240" ry="220" fill="url(#halo)"/>',
           '<ellipse cx="256" cy="240" rx="205" ry="185" fill="url(#halo)"/>')
arch = '<path d="M163.6 300.0V161.4A92.4 92.4 0 0 1 348.4 161.4V300.0" fill="none" stroke='
svg = once(svg, arch, arch + '"#1A1A1E" stroke-opacity=".45" stroke-width="32" stroke-linecap="round"/>' + arch)
svg = re.sub(r'<ellipse [^>]*fill="#000"[^>]*filter="url\(#blur8\)"/>', "", svg)      # shadows nobody sees at icon size
for t in (78, 75, 88, 45, 80):
    svg = svg.replace("{TINT%d}" % t, "#%02X%02X%02X" % tuple(round(v * (1 - t / 100) + 255 * t / 100) for v in acc))
svg = svg.replace("{ACCENT}", ACCENT).replace("{OUTER}", OUTER)
(data / "io.github.markuspeter.PTLA.svg").write_text(svg.rstrip("\n") + "\n")
