#!/data/data/com.termux/files/usr/bin/bash
set -e
cd "$(dirname "$0")/.."
mkdir -p paquetes
python -m pip download --dest paquetes --platform win_amd64 --python-version 3.11 --implementation cp --abi cp311 --only-binary=:all: "Flask>=3.0,<4.0"
echo "Paquetes de Windows descargados."
