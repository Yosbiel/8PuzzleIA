#!/data/data/com.termux/files/usr/bin/bash
cd "$(dirname "$0")/.."
python -m compileall -q backend tests
python -m unittest discover -s tests -v
