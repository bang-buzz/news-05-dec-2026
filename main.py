"""news-image-20261205 entry: copy the entry image to the output directory.

Deterministic, no network, standard library only. The image beside this
file (entry.png) is the entry: a one-page newspaper front page summing up
Saturday 5 December 2026, built from news verified against two independent
sources each (see SOURCES.md).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"), os.path.join(OUT, "entry.png"))
print("wrote entry.png")
sys.exit(0)
