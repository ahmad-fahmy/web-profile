#!/bin/sh
set -e
python3 build/build.py
bin/tailwindcss -i src/input.css -o assets/style.css --minify
echo "Build complete."
