#!/usr/bin/env bash
set -euo pipefail
if [ ! -x "esmini-demo/esmini-demo/bin/esmini" ]; then
  wget -q https://github.com/esmini/esmini/releases/latest/download/esmini-demo_Linux.zip -O esmini-demo.zip
  unzip -q -o esmini-demo.zip -d esmini-demo
  rm -f esmini-demo.zip
fi
