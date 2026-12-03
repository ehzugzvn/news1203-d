#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory (stdlib only)."""
import os, shutil

here = os.path.dirname(os.path.abspath(__file__))
out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out, "entry.png"))
