#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory."""
import os
import shutil
import sys

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(outdir, exist_ok=True)
shutil.copyfile(src, os.path.join(outdir, "entry.png"))
print("wrote", os.path.join(outdir, "entry.png"))
