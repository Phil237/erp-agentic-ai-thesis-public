#!/usr/bin/env python3
"""Count ERP and enterprise-system terms in each full text that was read.

Counting rule: whole PDF text (pdftotext), line-break hyphens rejoined, reference list
removed, journal and conference names not counted. Source documents are not redistributed;
the output (ft_erp_counts.json) is what the workbook uses.
"""
import csv, glob, json, re, subprocess
BASE='/home/user/workspace/'
E=re.compile(r'\b(ERP|enterprise resource planning|enterprise systems?|enterprise information systems?)\b',re.I)
VENUE=re.compile(r'International Conference on ENTERprise Information Systems',re.I)
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
reg={r['rid']:r for r in csv.DictReader(open(BASE+'pubrepo/evidence/03_Data_Sets/Screening_Register_540.csv'))}
docs={}
for p in glob.glob(BASE+'corpus/*.pdf')+glob.glob(BASE+'thesis/fulltext_oa/*.pdf')+glob.glob(BASE+'thesis/fulltext_oa/*.txt'):
    docs[p]=open(p,errors='ignore').read() if p.endswith('.txt') else subprocess.run(['pdftotext',p,'-'],capture_output=True).stdout.decode('utf8','ignore')
def count(t):
    t=re.sub(r'-\n','',t)
    i=max((m.start() for m in re.finditer(r'\n\s*(References|REFERENCES|R E F E R E N C E S)\s*\n',t)),default=-1)
    if i>len(t)*0.35: t=t[:i]
    return len(E.findall(VENUE.sub('',re.sub(r'\s+',' ',t))))
# R320: open-access publisher text retrieved 21 Dec 2026 (saved copy of the page text)
R320=json.load(open('/home/user/.perplexity/sessions/811cdc55-309f-49d0-996e-d9d7edf3a0b0/tool_calls/fetch_url/output_2c321cca318f459685969046870a7dd5.txt'))['content']
out={'R320':count(R320)}
IDS='R019 R025 R040 R058 R235 R277 R290 R291 R350 R391 R407 R424 R435 R445 R454 R461 R462 R465 R027 R252 R358 R065 R331 R457 R336 R470 R500 R099 R356'.split()
for rid in IDS:
    t=norm(reg[rid]['title'])[:45]
    m=[p for p,x in docs.items() if t in norm(x[:6000]) or p.split('/')[-1].split('.')[0]==rid]
    if not m: print(rid,'NO DOCUMENT MATCH'); continue
    p=max(m,key=lambda p:len(docs[p])); out[rid]=count(docs[p])
json.dump(out,open(BASE+'thesis/evidence_build/ft_erp_counts.json','w'),indent=1,sort_keys=True)
print(len(out),json.dumps(out,sort_keys=True))
