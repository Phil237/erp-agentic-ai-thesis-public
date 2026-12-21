import zipfile,re,json,glob,collections,csv
def norm(t): return re.sub(r'[^a-z0-9]+',' ',t.lower()).strip()
z=zipfile.ZipFile('/home/user/workspace/pubrepo/evidence/03_Data_Sets/ScienceDirect_Search_Exports.zip')
nov=collections.defaultdict(list)
for n in z.namelist():
    if n.endswith('.ris'):
        m=re.search(r'SD_(S\d[a-d])_',n); q=m.group(1)
        txt=z.read(n).decode('utf-8','ignore')
        for rec in txt.split('\nER  -'):
            ti=re.search(r'^(?:TI|T1)  - (.+)$',rec,re.M); doi=re.search(r'^DO  - (.+)$',rec,re.M); py=re.search(r'^(?:PY|Y1)  - (\d{4})',rec,re.M)
            if ti: nov[q].append((norm(ti.group(1)),(doi.group(1).strip() if doi else ''),py.group(1) if py else ''))
reg={r['title'] and norm(r['title']):r for r in csv.DictReader(open('/home/user/workspace/pubrepo/evidence/03_Data_Sets/Screening_Register_540.csv'))}
qs=json.load(open('queries.json'))
live={}
for k in qs:
    items=[]
    for f in sorted(glob.glob(f'results/{k}_*.json')): items+=json.load(open(f))
    live[k]=[norm(i['title']) for i in items]
rows=[];tot=dict(nov=0,live=0,both=0)
allnov=set();alllive=set();incl={r['rid'] for r in reg.values() if r['decision']=='I'}
for k in qs:
    N=set(t for t,_,_ in nov[k]); L=set(live[k])
    both=N&L
    rows.append((k,len(nov[k]),len(N),len(live[k]),len(L),len(both),len(N-L),len(L-N)))
    allnov|=N; alllive|=L
for r in rows: print(r)
print('all unique nov',len(allnov),'live',len(alllive),'both',len(allnov&alllive))
new=alllive-allnov
print('live not in nov',len(new))
inc_titles={norm(r['title']) for r in reg.values() if r['decision']=='I'}
print('included (46) titles in live union:',len(inc_titles&alllive),'of',len(inc_titles))
print('nov-only included:',[t[:60] for t in inc_titles-alllive][:20])
json.dump({'rows':rows,'new_titles':sorted(new),'included_missing_live':sorted(inc_titles-alllive)},open('comparison.json','w'),indent=1)
