#!/bin/bash
# Reconstruit le dossier : docx (node) → pdf (soffice) → numéros de page du sommaire (map-toc), jusqu'à stabilité (3 passes max).
set -e
cd "$(dirname "$0")"
prev=""
for i in 1 2 3; do
  node build-emma.js > build.log 2>&1 || { tail -20 build.log; exit 1; }
  soffice --headless --convert-to pdf --outdir . Planet_Aura_Sales_Playbook_FINAL_2026.docx > /dev/null 2>&1
  python3 -I map-toc-emma.py | tail -1
  cur=$(md5sum toc-pages-emma.json | cut -c1-32)
  if [ "$cur" = "$prev" ]; then echo "stable after pass $i"; break; fi
  prev=$cur
done
pdfinfo Planet_Aura_Sales_Playbook_FINAL_2026.pdf | grep Pages
