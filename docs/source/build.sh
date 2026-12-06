#!/usr/bin/env bash
# Rebuilds docs/Documentacion-SauceDemo-E2E.pdf from the current code. Needs python3, google-chrome and poppler-utils.
set -euo pipefail
S="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; T="$(mktemp -d)"; trap 'rm -rf -- "${T:?}"' EXIT
cp -r "$S/files.py" "$S/gen.py" "$S/img" "$S/run.log" "$T/"
cd "$S/../.."
pdf() { python3 "$T/gen.py"; google-chrome --headless=new --disable-gpu --user-data-dir="$T/chrome" --no-pdf-header-footer --generate-pdf-document-outline --print-to-pdf="$T/out.pdf" "file://$T/doc.html" >/dev/null 2>&1; }
pdf
python3 - "$T" <<'E'
import sys,json,subprocess,re
D=sys.argv[1]; toc=json.load(open(D+'/toc.json')); T=subprocess.run(['pdftotext','-layout',D+'/out.pdf','-'],capture_output=True,text=True).stdout.split('\f')
N=lambda s:re.sub(r'\s+','',s); first=next(i for i,p in enumerate(T) if i>1 and N('Quéesesteproyecto') in N(p) and 'Índice' not in p and 'saucedemo.com' in p)
pg={};cur=first
for l,i,t in toc:
    key=N(re.sub(r'^\d+\.\s','',t))
    for k in range(cur,len(T)):
        if any(N(re.sub(r'^\s*\d+\s+','',x))==key or N(x)==key for x in T[k].split('\n')): pg[i]=k+1; cur=k; break
    else: sys.exit('no page for '+t)
json.dump(pg,open(D+'/pages.json','w')); print(len(pg),'of',len(toc),'entries,',len(T)-1,'pages')
E
pdf
cp "$T/out.pdf" "$S/../Documentacion-SauceDemo-E2E.pdf"
