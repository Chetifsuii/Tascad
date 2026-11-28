#!/usr/bin/env bash
# Tascad rebrand: OpenCADStudio -> Tascad.
# Usage: ./rebrand.sh <github_user>
# Keeps LICENSE and THIRD_PARTY.md untouched (GPL-3.0 attribution).
set -euo pipefail
GH="${1:-TASCAD_GITHUB_USER}"

cd "$(dirname "$0")"

# 1. Text replacements in every text file (longest patterns first)
grep -rIl --exclude-dir=.git --exclude=LICENSE --exclude=THIRD_PARTY.md --exclude=rebrand.sh \
  -e "OpenCADStudio" -e "OpenCadStudio" -e "Open CAD Studio" -e "OpenCAD Studio" \
  -e "opencadstudio" -e "open-cad-studio" -e "open_cad_studio" -e "OPENCADSTUDIO" \
  -e "HakanSeven12" -e "OCS Web" . \
| xargs -r sed -i \
  -e "s#HakanSeven12/OpenCADStudio#${GH}/Tascad#g" \
  -e "s#io\.github\.HakanSeven12\.OpenCadStudio#io.github.${GH}.Tascad#g" \
  -e "s#HakanSeven12\.github\.io/OpenCADStudio#${GH}.github.io/Tascad#g" \
  -e "s#HakanSeven12#${GH}#g" \
  -e "s#Open CAD Studio#Tascad#g" \
  -e "s#OpenCAD Studio#Tascad#g" \
  -e "s#OpenCADStudio#Tascad#g" \
  -e "s#OpenCadStudio#Tascad#g" \
  -e "s#open-cad-studio#tascad#g" \
  -e "s#open_cad_studio#tascad#g" \
  -e "s#opencadstudio#tascad#g" \
  -e "s#OPENCADSTUDIO#TASCAD#g" \
  -e "s#OCS Web#Tascad Web#g"

# 2. Rename files and directories (deepest first)
find . -path ./.git -prune -o -depth \( -iname "*OpenCADStudio*" -o -iname "*OpenCadStudio*" -o -iname "*open-cad-studio*" -o -iname "*HakanSeven12*" \) -print \
| while read -r p; do
    d=$(dirname "$p"); b=$(basename "$p")
    nb=$(echo "$b" | sed -e "s/OpenCADStudio/Tascad/g" -e "s/OpenCadStudio/Tascad/g" -e "s/opencadstudio/tascad/g" -e "s/open-cad-studio/tascad/g" -e "s/HakanSeven12/${GH}/g")
    [ "$b" != "$nb" ] && git mv -f "$p" "$d/$nb" 2>/dev/null || mv -f "$p" "$d/$nb"
  done

echo "Rebrand done for github user: ${GH}"
