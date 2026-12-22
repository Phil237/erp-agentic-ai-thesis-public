import csv,json,re,collections,datetime
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
from openpyxl.utils import get_column_letter
PUB='/home/user/workspace/pubrepo/evidence/03_Data_Sets/'
TH='/home/user/workspace/thesis/'
reg=list(csv.DictReader(open(PUB+'Screening_Register_540.csv')))
ris=json.load(open(TH+'evidence_build/ris_records.json'))
queries=json.load(open(TH+'rerun/queries.json'))
ext=list(csv.DictReader(open(PUB+'Extraction_full_text.csv')))
app=list(csv.DictReader(open(PUB+'Appraisal_full_text.csv')))
resc=json.load(open(TH+'diagnostics/rescreen_results.json'))
oa=json.load(open(TH+'diagnostics/oa_status_25.json'))
erp_re=re.compile(r'\b(ERP|enterprise resource planning|enterprise systems?|enterprise information systems?)\b',re.I)

FT_EXCL={'R065':('F2','Enterprise-architecture dynamism studied without connection to process execution','original'),
 'R331':('F2','Optimisation of process placement across cloud and edge for throughput and timeliness; adaptability not conceptualised','original'),
 'R457':('F2','Retrieval-augmented generation deployment stack on an open-source ERP platform; no agility construct','original'),
 'R336':('F2','Attention-based architecture for business information systems evaluated on latency and prediction accuracy; ERP appears as a comparator, no process-adaptation construct','21 Dec 2026 open-access PDF (publisher, CMC)'),
 'R470':('F2','Generative-AI maturity model for new product development; ERP named once as an integration target, no process-adaptation construct','21 Dec 2026 open-access PDF (publisher, JMTM)'),
 'R500':('F2','Cost-aware placement of integration processes across clouds; ERP appears as an example message source, no adaptability construct','21 Dec 2026 open-access preprint (arXiv)'),
 'R099':('F2','Structural model of service orientation in 131 organisations; the outcome is a strategy construct, not the adaptability of processes','web-search document'),
 'R356':('F2','Concept-drift detection in an event log; detects that a process has changed, not its ability to change','web-search document')}
NEWFT={'R320':'21 Dec 2026 open-access PDF (publisher, IJOPM)','R336':FT_EXCL['R336'][2],'R470':FT_EXCL['R470'][2],'R500':FT_EXCL['R500'][2]}
oa_map={o[0]:o for o in oa}

ftcount=json.load(open(TH+'evidence_build/ft_erp_counts.json'))

# ---------- register extended
def tak(r):
    d=ris[r['doi'].lower().replace('https://doi.org/','')]
    return d
E_blk=re.compile(r'enterprise resource planning|\bERP\b|enterprise systems?|enterprise information systems?|cloud ERP|cloud-based ERP|ERP-enabled|ERP system',re.I)
A_blk=re.compile(r'business process agility|process agility|business process flexibility|process flexibility|process adaptability|business process adaptability|process reconfiguration|business process reconfiguration|process adaptation|business process adaptation',re.I)
final_status={}
for r in reg:
    if r['decision']=='E': final_status[r['rid']]='Excluded at title/abstract ('+r['reason_code']+')'
    elif r['rid'] in FT_EXCL: final_status[r['rid']]='Excluded at full text ('+FT_EXCL[r['rid']][0]+')'
    elif r['full_text_verified']=='Y' or r['rid']=='R320': final_status[r['rid']]='Included, full text'
    else: final_status[r['rid']]='Included, abstract level only'
reg_rows=[]
for r in reg:
    d=tak(r); t=d['title']+' '+d['kw']+' '+d['ab']
    reg_rows.append([r['rid'],r['year'],r['journal'],r['title'],r['doi'],d['ty'],r['streams'],', '.join(sorted(set(q for q in d['queries'] if q))),'Y' if E_blk.search(t) else 'N','Y' if A_blk.search(t) else 'N',len(d['ab']),r['decision'],r['reason_code'],r['justification'],final_status[r['rid']]])

# ---------- PRISMA
pris=[('Records identified from ScienceDirect (14 queries, 18 export files)',928,''),
('Duplicates removed',388,'exact DOI, then normalised title plus year'),
('Records screened at title, abstract and keywords',540,''),
('Excluded at title and abstract',488,'T1 373; T6 45; T8 28; T2 23; T4 11; T3 8; after the second-pass check'),
('Reports sought for retrieval',52,''),
('Reports retrieved and read in full',30,'26 from the document archive, 4 open-access PDFs retrieved on 21 Dec 2026'),
('Reports not retrieved',22,'no open-access route found, or route blocked; abstract-level evidence only'),
('Reports assessed for eligibility at full text',30,'F1 to F11'),
('Excluded at full text',8,'F2: R065, R099, R331, R356, R457 (archive); R336, R470, R500 (open access)'),
('Studies included in the review',44,'22 full text + 22 abstract level'),
('of which appraised and extracted at full text',22,''),
('of which abstract-level evidence only',22,'')]

# ---------- streams
fs=[r for r in reg if final_status[r['rid']].startswith('Included')]
def sc(rows):
    c=collections.Counter()
    for r in rows:
        for s in r['streams'].split(';'): c[s]+=1
    return c
inc46=[r for r in reg if r['decision']=='I']
ftrows=[r for r in fs if final_status[r['rid']]=='Included, full text']
streams=[]
raw={'S1':422,'S2':152,'S3':51,'S4':131,'S5':172}; uniq=sc(reg)
for s in ['S1','S2','S3','S4','S5']:
    streams.append([s,raw[s],uniq[s],sc(inc46)[s],sc(fs)[s],sc(ftrows)[s]])

# ---------- Query log
meta={
'S1a':('S1','ERP block 1 x agility block 1 (core pairing)','458','245 (2020-2027)',3,'Core phenomenon. Eight-operator ceiling forced the S1 pairing to be split into four complete sub-queries (S1a to S1d); the union is the S1 concept.'),
'S1b':('S1','ERP block 1 x agility block 2 (reconfiguration, adaptation)','195','99 (2020-2027)',2,'Second phenomenon vocabulary (reconfiguration, adaptation), same ERP block.'),
'S1c':('S1','ERP block 2 x agility block 1','96','44 (2020-2027)',1,'Second enterprise-system vocabulary (enterprise information system, cloud ERP), agility block 1.'),
'S1d':('S1','ERP block 2 x agility block 2','38','19 (2020-2027)',1,'Second enterprise-system vocabulary, agility block 2; smallest result set.'),
'S2a':('S2','Technological capability added to ERP x process agility','50','',1,'RQ2: technological and IT capability vocabulary.'),
'S2b':('S2','Integration and interoperability added','54','',1,'RQ2: integration and interoperability vocabulary.'),
'S2c':('S2','Automation and orchestration added','42','',1,'RQ2: automation and orchestration vocabulary.'),
'S3a':('S3','FaaS / serverless added to ERP x process agility','1','',1,'RQ2 cloud and serverless probe. S3b (a serverless-terminology variant) returned 0 in the pilot and was not run as an export.'),
'S3c':('S3','FaaS / serverless x ERP x workflow or business process','47','',1,'Sensitivity route: agility vocabulary relaxed because the direct intersection (S3a) was 1. Records had to meet eligibility on their own merits.'),
'S4c':('S4','Agentic AI x ERP x workflow or business process','111','',2,'Sensitivity route: direct intersections S4a and S4b returned 0 in the pilot, so agility vocabulary was relaxed. Records had to meet eligibility on their own merits.'),
'S5a':('S5','Implementation and adoption added','53','',1,'RQ3: organisational mechanism vocabulary (implementation, adoption).'),
'S5b':('S5','Readiness and governance added','36','',1,'RQ3: readiness and governance vocabulary. Count accepted after the year filter was corrected to 2020-2026.'),
'S5c':('S5','Coordination and competence added','41','',1,'RQ3: coordination and competence vocabulary.'),
'S5d':('S5','Institution and regulation added','34','',1,'RQ3: institutional and regulatory vocabulary (environmental dimension).')}
exp={'S1a':247,'S1b':111,'S1c':44,'S1d':20,'S2a':52,'S2b':56,'S2c':44,'S3a':1,'S3c':50,'S4c':131,'S5a':55,'S5b':38,'S5c':43,'S5d':36}
pq=collections.defaultdict(lambda:[0,0,0,0])
for d in ris.values():
    t=d['title']+' '+d['kw']+' '+d['ab']; e=bool(E_blk.search(t)); a=bool(A_blk.search(t))
    for q in set(d['queries']):
        pq[q][0]+=1; pq[q][1]+=e; pq[q][2]+=a; pq[q][3]+=(e and a)
qrows=[]
for q,s in queries.items():
    m=meta[q]
    qrows.append([q,m[0],m[1],s,s.count(' OR ')+s.count(' AND '),'Protocol: Title, abstract or keywords. Not recorded at execution; see Probe sheet','2020-2026 (pilot of S1: 2020-2027)','25-28 Nov 2026 (pilots 21 Sep 2026)',m[2],m[3],exp[q],m[4],pq[q][1],pq[q][2],pq[q][3],m[5]])

# ---------- rerun protocol
import urllib.parse
rr=[]
for q,s in queries.items():
    for field in ('qs','tak'):
        url='https://www.sciencedirect.com/search?'+field+'='+urllib.parse.quote(s,safe='')+'&years=2020%2C2021%2C2022%2C2023%2C2024%2C2025%2C2026&show=100'
        rr.append([q,'Advanced Search "Find articles with these terms" (qs)' if field=='qs' else 'Advanced Search "Title, abstract or author-specified keywords" (tak)',field,url,exp[q],'','','','not run: access blocked on 21 Dec 2026'])

# ---------- probes
probes=[['S1a','qs (general box)','2020-2026','205','21 Dec 2026','Parenthesised string as in Query_Log; 205 result links with 205 distinct DOIs read from the page; no screenshot retained'],
['S1a','tak (title, abstract, keywords)','2020-2026','2','21 Dec 2026','Parenthesised string; no screenshot retained'],
['S2a','qs (general box)','2020-2026','35','21 Dec 2026','Pilot count 50 (21 Sep 2026), export 52 (Nov 2026); no screenshot retained'],
['S2a','tak (title, abstract, keywords)','2020-2026','0','21 Dec 2026','No screenshot retained'],
['S3b','pilot, title/abstract/keywords field as instructed','2020-2026','0','21 Sep 2026','Pilot-only query: ("enterprise resource planning" OR ERP) AND ("business process agility" OR "process agility") AND ("serverless computing" OR "cloud function"); not exported'],
['S4a','pilot, same settings','2020-2026','0','21 Sep 2026','Pilot-only query: ... AND ("agentic AI" OR "agentic artificial intelligence"); not exported'],
['S4b','pilot, same settings','2020-2026','0','21 Sep 2026','Pilot-only query: ... AND ("AI agent" OR "autonomous AI"); not exported'],
['S1a','qs, parentheses removed','2020-2026','4,560','21 Dec 2026','Without grouping the Boolean logic collapses and ERP also matches event-related potential literature; shows that the executed strings must have been parenthesised']]

# ---------- screening reasons
rc=collections.Counter(r['reason_code'] for r in reg if r['decision']=='E')
defs={'T1':'No enterprise-system or business-process-system anchor in title, abstract or keywords (register wording; Chapter 1 now states the same)','T6':'Ineligible publication type (index, contents, glossary, book chapter)','T8':'Out of domain; no management or information-systems content','T2':'No process-level agility, adaptation or reconfiguration phenomenon','T4':'Technology or capability incidental to the phenomenon','T3':'Wrong agility domain'}
reasons=[[k,defs[k],v,round(100*v/488,1)] for k,v in sorted(rc.items(),key=lambda x:-x[1])]

# ---------- rescreen
rs=[[r['k'],r['rid'],r['year'],r['title'],r['orig'],r['orig_code'] or '',r['strict'],'I' if r['strict_inc'] else 'E',r['flag']] for r in resc]
def kap(f):
    tp=sum(1 for r in resc if r['orig']=='I' and r[f]); fn=sum(1 for r in resc if r['orig']=='I' and not r[f])
    fp=sum(1 for r in resc if r['orig']=='E' and r[f]); tn=sum(1 for r in resc if r['orig']=='E' and not r[f])
    n=len(resc); po=(tp+tn)/n; pe=((tp+fn)*(tp+fp)+(fp+tn)*(fn+tn))/n**2
    return tp,fn,fp,tn,round(po,3),round((po-pe)/(1-pe),2)
rsum=[]
for lab,f in [('Strict reading of the published T1 definition (ERP or enterprise-system term required)','strict_inc'),('Register wording (enterprise-system or business-process anchor with process-level relevance); uncertain cases excluded','broad_inc'),('Register wording; uncertain cases included','broad_inc_u')]:
    rsum.append([lab]+list(kap(f)))
ex_ok=[r for r in resc if r['orig']=='E']
code_agree=sum(1 for r in ex_ok if r['orig_code']==r['strict'] and not r['broad_inc_u'])
# ---------- full-text retrieval
ftr=[]
for r in inc46:
    rid=r['rid']
    if r['full_text_verified']=='Y' and rid in NEWFT: route=NEWFT[rid]; out='Read in full'
    elif r['full_text_verified']=='Y': route=('Document archive: web-search document, title-verified' if rid in ('R019','R099','R356','R454') else 'Document archive: ScienceDirect download, title-verified'); out='Read in full'
    elif rid in NEWFT: route=NEWFT[rid]; out='Read in full'
    else:
        o=oa_map.get(rid); 
        route='Publisher page, no access route found' if not (o and o[2]) else 'Open-access location listed ('+str(o[3])+') but file not retrievable on 21 Dec 2026'
        out='Not retrieved'
    status=final_status[rid]
    ftr.append([rid,r['year'],r['title'],r['doi'],route,out,status,(oa_map[rid][3] if rid in oa_map else ''),ftcount.get(rid,'')])
# R373: HAL abstract page read
for row in ftr:
    if row[0]=='R373': row[4]='HAL record page (abstract only); PDF blocked'; 
# ---------- ERP anchor
ANCH=[]
for r in fs:
    rid=r['rid']; d=tak(r); t=d['title']+' '+d['kw']+' '+d['ab']; n_abs=len(erp_re.findall(t))
    ft=ftcount.get(rid)
    if ft is not None:
        cls='Explicit' if (ft>=8 or n_abs>=3) else ('Incidental' if ft>=1 else 'None')
        basis=f'{ft} term mentions in full text; {n_abs} in title, abstract, keywords'
    else:
        cls='Named in abstract' if n_abs>=1 else 'Not named in abstract'
        basis=f'abstract level only; {n_abs} term mentions in title, abstract, keywords'
    ANCH.append([rid,r['year'],r['title'],final_status[rid],ft if ft is not None else '',n_abs,cls,basis])
ANCH.sort()
anch_ct=collections.Counter(a[6] for a in ANCH)
json.dump(dict(anch=anch_ct,rsum=rsum,code_agree=code_agree,n_ex=len(ex_ok),streams=streams),open(TH+'evidence_build/summary.json','w'),default=str)
print(anch_ct,rsum,code_agree,len(ex_ok)); print(streams)

# ---------- proposition traceability
AUTH={'R027':'Belkadi et al. 2022','R252':'Amarilli & Facchini 2026','R358':'Donadello et al. 2023','R058':'Andrews et al. 2021','R291':'Wijnhoven et al. 2023','R277':'Seiger et al. 2022','R462':'Behrendt et al. 2026','R235':'Ofoeda et al. 2024','R260':'Ku 2022','R185':'Plugge et al. 2023','R320':'Saïah et al. 2023','R391':'Calvanese et al. 2026','R454':'Kumar et al. 2026','R424':'Kapkowicz & Wieczorkowski 2026','R350':'Skolik et al. 2026','R461':'Crespo Márquez & Gómez Fernández 2026 (ESWA)','R445':'Göndöcs et al. 2025','R399':'Chen et al. 2026','R435':'Márquez & Gómez Fernández 2026 (CAIE)','R290':'Eris Maghfiroh et al. 2026','R526':'Wang et al. 2021','R331':'excluded at full text (F2)','R500':'Ritter 2022 (excluded at full text, F2)'}
design={r['Record']:r['Family'] for r in app}
prox={e['Record']:e['Proximity'] for e in ext}
props=[('P1','Where process logic resides, not functional richness, determines ERP-enabled process agility',['R058','R291'],'Moderate'),
('P2','Event-driven integration raises responsiveness only where event processing is separated from process logic',['R277','R462'],'Low'),
('P3','Integration capability yields process agility through reconfiguration of process and partner arrangements',['R235','R320','R260','R185'],'Low'),
('P4','Autonomous execution yields agility only with a governance layer that authorises, records and reverses adaptation',['R391','R454','R424','R350'],'Moderate (conceptual), Low (empirical)'),
('P5','Explainability is the mechanism through which autonomous adaptation becomes organisational practice',['R461','R445','R399'],'Low'),
('P6','Without conversion conditions, capability produces stalled adoption',['R435','R290'],'Moderate'),
('P7','Cloud and serverless platform relationship to agility is not established',['R526','R500','R331'],'Not a finding about the world')]
trace=[]; rob=[]
for pid,txt,ids,grade in props:
    for i in ids:
        lvl='Full text' if (i in ftcount or i=='R320') and i not in FT_EXCL else ('Excluded at full text' if i in FT_EXCL else 'Abstract level')
        trace.append([pid,i,AUTH.get(i,''),lvl,design.get(i,''),prox.get(i,''),ftcount.get(i,''),])
    ft_ok=[i for i in ids if i in design]
    des={design[i] for i in ft_ok}
    erp_ex=[i for i in ft_ok if ftcount.get(i,0)>=8]
    adj_free=[i for i in ft_ok if prox.get(i)=='Direct']
    lo='Fragile: removing any one full-text study leaves a single study' if 0<len(ft_ok)<=2 else ('Not applicable: no full-text study' if not ft_ok else 'Holds: at least three full-text studies remain after removing one' if len(ft_ok)>=4 else 'Check')
    rob.append([pid,grade,len(ids),len(ft_ok),len(des),len(erp_ex),len(adj_free),lo])
# ---------- write workbook
wb=Workbook()
hdrfill=PatternFill('solid',fgColor='1F3864'); hf=Font(color='FFFFFF',bold=True)
def sheet(name,headers,rows,widths=None,note=None):
    ws=wb.create_sheet(name[:31])
    r0=1
    if note:
        ws.cell(1,1,note).alignment=Alignment(wrap_text=True,vertical='top'); ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=max(len(headers),4)); ws.row_dimensions[1].height=60; r0=2
    for j,h in enumerate(headers,1):
        c=ws.cell(r0,j,h); c.fill=hdrfill; c.font=hf; c.alignment=Alignment(wrap_text=True,vertical='center')
    for i,row in enumerate(rows,r0+1):
        for j,v in enumerate(row,1):
            c=ws.cell(i,j,v); c.alignment=Alignment(wrap_text=True,vertical='top')
    for j,w in enumerate(widths or [18]*len(headers),1): ws.column_dimensions[get_column_letter(j)].width=w
    ws.freeze_panes=ws.cell(r0+1,1)
    ws.auto_filter.ref=f'A{r0}:{get_column_letter(len(headers))}{r0+len(rows)}'
    return ws
ws=wb.active; ws.title='README'
readme=[
['Master Evidence Workbook','ERP-Enabled Process Agility: A Systematic Literature Review (Ekwebe, TSI Riga)'],
['Version','v1.1, updated 22 December 2026'],
['Purpose','Consolidates every log behind the thesis in one file. It supplements, and does not replace, the individual files in the evidence package (screening register CSV, extraction and appraisal CSVs, RIS exports, scripts).'],
['Repository','https://github.com/Phil237/erp-agentic-ai-thesis-public (tag v1.1-review-response)'],
['Sheets',''],
['  Query_Log','All 14 executed ScienceDirect queries: exact strings, operator counts, dates, counts, rationale, and the share of returned records that carry the query terms in title, abstract or keywords.'],
['  Rerun_Protocol','Permalinks for re-running every query in both search boxes; result cells are left for the reader or examiner to complete. Completed by the author on 21 Dec 2026 in the general box; results are in Rerun_Results. Cells for the title, abstract and keywords box are left blank for a reader to complete.'],
['  Probe_Results','Exploratory probes made before the full re-run (no screenshots).'],
['  Rerun_Results','Per-query comparison of the 21 Dec 2026 re-run with the November exports, with the count shown on each results page and the screenshot file name.'],
['  Rerun_Titles','Every result returned by the re-run: query, page, rank, title, publication line, whether the title is in the November export of that query, and the DOI where the title matches a register record.'],
['  Rerun_Export_Only','Export entries (distinct titles) that did not return in the re-run, with DOI, year, register decision and final status.'],
['  PRISMA_Counts','Flow of records with reconciliation checks.'],
['  Stream_Reconciliation','Raw, unique, included and full-text counts per stream.'],
['  Screening_Register','All 540 unique records with stream, query of origin, publication type, term flags, decision, reason and final status.'],
['  Exclusion_Reasons','Title and abstract exclusion codes with counts.'],
['  Rescreen_Sample','Blind pass by an AI model on the 106 sampled records (46 included and 60 excluded at the first pass); an additional consistency check.'],
['  Rescreen_Summary','AI check against the first pass: agreement and Cohen kappa under three readings of the eligibility rule.'],
['  FullText_Retrieval','Retrieval route and outcome for the 52 records sought in full.'],
['  Extraction, Appraisal','Findings and appraisal for the 22 studies read in full.'],
['  Second_Pass, Second_Pass_Summary','Repeat screening of the 106 records by the researcher, compared with the first pass.'],
['  Reconciliation, Extra_Check','Decision on each of the 28 disagreements; records added after the keyword check; full-text outcomes of added records.'],
['  ERP_Anchor','Per included study: how often ERP or enterprise-system terms occur, and a three-level anchor class.'],
['  Proposition_Trace, Robustness','Which studies support each proposition, and how the grade holds up when abstract-level, adjacent or non-ERP studies are removed, and under leave-one-out.'],
['  Change_Log','What changed in this version and why.'],
['Limits','Single researcher; one database; the second pass is repeat screening by the same person (kappa 0.47), with AI assistance in preparing reconciliation proposals, and is not independent dual screening; the keyword check of other exclusions was not exhaustive. The 21 Dec 2026 re-run reproduced 740 of 757 results but not 180 of the 928 export entries; matching was by normalised title because results pages show no DOI; 62 of the 68 titles not returned are Emerald articles; the November search box was not recorded and is inferred (general box).']]
for i,(a,b) in enumerate(readme,1):
    ws.cell(i,1,a).font=Font(bold=True); ws.cell(i,2,b).alignment=Alignment(wrap_text=True,vertical='top')
ws.column_dimensions['A'].width=30; ws.column_dimensions['B'].width=120
sheet('Query_Log',['Query','Stream','Concept','Exact string (as entered)','Boolean operators','Search field','Year filter','Dates','Pilot count (21 Sep 2026)','Pilot count with year filter','Export records (Nov 2026)','Export files','Records with an enterprise-system term in title/abstract/keywords','Records with a phenomenon term in title/abstract/keywords','Records with both','Rationale'],qrows,[8,8,34,70,10,26,18,22,12,16,12,8,16,16,10,60])
sheet('Rerun_Protocol',['Query','Box','Parameter','Permalink','Count at export (Nov 2026)','Count on re-run','Date and time of re-run','Screenshot file','Status'],rr,[8,40,8,90,12,12,18,22,32],'Open each permalink while signed in through the institutional route, record the count shown in the page heading, and save a screenshot. Compare the DOIs of the first 100 results with the corresponding RIS file.')
sheet('Probe_Results',['Query','Box','Years','Result count','Date','Note'],probes,[8,30,12,14,14,90])
sheet('PRISMA_Counts',['Stage','n','Note'],[list(p) for p in pris],[70,10,80])
sheet('Stream_Reconciliation',['Stream','Raw records','Unique records with membership','Included at title/abstract (52)','Included after full text (44)','Of which full text (22)'],streams,[10,12,18,18,18,16],'Counting rule: a record counts once in every stream it belongs to, so columns do not sum to the totals. 69 of 540 unique records belong to more than one stream (13 in two, 55 in three, 1 in four); 9 of the 52 included records do.')
sheet('Screening_Register',['rid','year','journal','title','doi','RIS type','streams','queries of origin','ERP/enterprise-system term in title, abstract, keywords','Phenomenon term in title, abstract, keywords','abstract length (chars)','title/abstract decision','reason code','justification','final status'],reg_rows,[8,6,28,60,28,8,10,14,12,12,10,8,8,40,28])
sheet('Exclusion_Reasons',['Code','Definition','n','% of 488'],reasons,[8,80,8,10])
sheet('Rescreen_Sample',['Blind id','rid','year','title','Original decision','Original code','Re-screen code (strict)','Re-screen strict include','Register-wording flag (I include, U uncertain)'],rs,[8,8,6,70,10,10,14,12,16],'AI-assisted second pass on title, shortened abstract and keywords, completed blind to the original decisions. Not independent dual screening.')
sheet('Rescreen_Summary',['Reading of the eligibility rule','Both include','Original include, re-screen exclude','Original exclude, re-screen include','Both exclude','Observed agreement','Cohen kappa'],rsum,[70,10,14,14,10,12,10],f'AI consistency check against the first pass. Sample is stratified (46 included, 60 excluded), so kappa describes this sample and not the full register. Among the {len(ex_ok)} first-pass exclusions, the AI agreed on the code in {code_agree} cases.')
# ---------- researcher second pass and reconciliation
hp=json.load(open(TH+'diagnostics/human_second_pass.json'))
first={r['rid']:r['orig'] for r in resc}
byrid={r['rid']:r for r in reg}
sp=[[h[0],h[1],byrid[h[1]]['title'],first[h[1]],h[2],h[3] or '',h[4] or '',byrid[h[1]]['decision']] for h in hp]
sheet('Second_Pass',['Blind id','rid','title','First pass','Second pass','Second-pass code','Second-pass note','Reconciled decision'],sp,[8,8,70,10,12,10,60,12],'Repeat screening by the same researcher on title and shortened abstract, with the PDF abstract consulted for some records.')
def kp(unc):
    a=b=c=d=0
    for h in hp:
        x=first[h[1]]=='I'; y=h[2].lower().startswith('inc') or (unc and h[2].lower().startswith('unc'))
        a+=x and y; b+=x and not y; c+=(not x) and y; d+=(not x) and (not y)
    n=a+b+c+d; po=(a+d)/n; pe=((a+b)*(a+c)+(c+d)*(b+d))/n**2
    return [a,b,c,d,round(po,3),round((po-pe)/(1-pe),2)]
hs=[['Uncertain counted as exclude']+kp(False),['Uncertain counted as include']+kp(True)]
print(hs)
sheet('Second_Pass_Summary',['Reading','Both include','First include, second exclude','First exclude, second include','Both exclude','Observed agreement','Cohen kappa'],hs,[36,12,16,16,12,12,12])
from openpyxl import load_workbook as _lw
src=_lw(TH+'Screening_Reconciliation.xlsx',data_only=True)
for sn,nm,w in [('Reconciliation','Reconciliation',[8,60,14,14,12,70,24]),('Extra_check_and_full_text','Extra_Check',[8,32,24,28,22,70,24])]:
    rows=[list(r) for r in src[sn].iter_rows(values_only=True) if any(r)]
    if nm=='Extra_Check':
        rows=[rows[0]]+[r[:6]+['Accepted 22 Dec 2026'] if r[0] else r for r in rows[1:]]
    ren={'Register':'First pass','Your second pass':'Second pass','Proposed final':'Reconciled outcome','Your final decision':'Decision','Your decision':'Decision','Title/abstract proposal':'Title/abstract outcome','Proposed full-text outcome':'Full-text outcome'}
    sheet(nm,[ren.get(str(h),str(h)) for h in rows[0]],rows[1:],w)

sheet('FullText_Retrieval',['rid','year','title','doi','Route','Outcome','Final status','Open-access status (OpenAlex, 21 Dec 2026)','ERP-term mentions in full text'],ftr,[8,6,60,28,50,16,28,16,12])
sheet('Extraction',['Record','RQ','Finding extracted','Relationship','Proximity','Locator'],[[e['Record'],e['RQ'],e['Finding extracted'],e['Relationship'],e['Proximity'],e['Locator']] for e in ext],[8,12,100,14,12,40])
sheet('Appraisal',['Record','Design','Family','Criterion ratings','Overall judgement'],[[a['Record'],a['Design'],a['Family'],a['Criterion ratings'],a['Overall judgement']] for a in app],[8,70,16,50,14])
sheet('ERP_Anchor',['rid','year','title','final status','ERP-term mentions in full text','mentions in title/abstract/keywords','Anchor class','Basis'],ANCH,[8,6,60,26,12,12,20,50],'Explicit: eight or more full-text mentions or three or more in title, abstract and keywords. Incidental: one to seven full-text mentions. None: no mention in the full text. For abstract-level studies the full text was not read, so only the abstract can be classified.')
sheet('Proposition_Trace',['Proposition','rid','Study','Evidence level','Design family','Proximity','ERP-term mentions in full text'],trace,[10,8,40,20,16,12,12])
sheet('Robustness',['Proposition','Grade in Chapter 3','Supporting studies cited','Of which read in full','Distinct designs among full-text studies','Full-text studies with explicit ERP anchor','Full-text studies coded direct','Leave-one-out result'],rob,[10,28,12,12,14,14,14,80],'Re-grade rule from Chapter 3: Moderate needs at least two designs converging with at least one empirical. Low is one design or one setting. A proposition whose grade drops under leave-one-out depends on a single study.')
cl=[['21 Dec 2026','Search documentation','Appendix A rewritten: one row per query with exact string, operators, dates, counts and rationale; S3b, S4a, S4b recorded as pilot-only zero-result probes; search-field statement corrected to what could be verified.'],
['21 Dec 2026','Retrieval behaviour','Replaced the claim of disjunctive expansion (38 of 540, 4.9 to 7.6 per cent) with recomputed figures: 40 of 540 carry an enterprise-system term and 14 a phenomenon term in title, abstract or keywords; none carry both; 486 carry neither. Mechanism not established.'],
['21 Dec 2026','Full-text retrieval','Four of 25 abstract-level studies obtained in full text from open-access routes: R320 included (extracted and appraised); R336, R470, R500 excluded at full text (F2). Included studies 43 to 40; full text 18 to 19; abstract level 25 to 21.'],
['21 Dec 2026','Eligibility wording','T1 restated to match the register wording (enterprise-system or business-process-system anchor). Blind re-screen shows the published wording was stricter than the rule applied.'],
['21 Dec 2026','Stream counts','Recomputed from the register. Included by stream (46 at title/abstract): S1 29, S2 7, S3 2, S4 16, S5 7; 8 included records in more than one stream (earlier text: 13).'],
['21 Dec 2026','Traceability','Record identifiers added to Chapters 2 and 3; Proposition_Trace and Robustness sheets added; ERP-anchor class added per study.'],
['21 Dec 2026','Proposition grading','P3 regraded from moderate (mechanism) to low: the grading rule needs two design families among full-text studies; the two full-text studies (R235, R320) are both qualitative and abstract-level studies cannot lift a grade. Robustness sheet added.'],
['21 Dec 2026','Design families','Abstract-level design families recomputed by the author from abstracts (design science 5, review 3, qualitative 1, conceptual 2, quantitative 10); the earlier split was not reproducible.'],
['21 Dec 2026','Re-run','All 14 strings re-run through an institutional sign-in in the general box (years 2020-2026): 757 results, 740 in the November exports, 7 new, 180 export entries not returned. Title, abstract and keywords box returns almost nothing (S1a 2, S2a 0). Appendix A.6 and sheets Rerun_Results, Rerun_Titles, Rerun_Export_Only.'],
['21 Dec 2026','Search box','Thesis now states that the November searches were most likely run in the general box and not in the field the protocol specified; inferred, not recorded.'],
['22 Dec 2026','Second pass','Researcher repeat screening of 106 records (agreement 0.736, kappa 0.47) and reconciliation of 28 disagreements; keyword check of other exclusions. Six records added (R027, R099, R105, R252, R356, R358). Included at title and abstract 46 to 52; full-text reports 25 to 30; included studies 40 to 44 (22 full text, 22 abstract level).'],
['22 Dec 2026','ERP anchor','Terms recounted on complete document texts (earlier counts used truncated text). Full-text studies: 9 explicit, 11 incidental, 2 none. Both an ERP term and a process-agility term occur in 142 of 377 archived documents (earlier text: 17).'],
['22 Dec 2026','Corrections','Records without abstract are 16 T6 and 6 T1 (earlier text: 16 book chapters and 6 T1). Design-science evaluation sentence recounted (partial in 5 of 7).'],
['22 Dec 2026','Proposition grades','No grade changed.']]

# ---------- re-run sheets
import glob as _g, json as _j, csv as _c, zipfile as _z
def rn(t): return re.sub(r'[^a-z0-9]+',' ',t.lower()).strip()
RR=TH+'rerun/'
qj=_j.load(open(RR+'queries.json'))
zf=_z.ZipFile('/home/user/workspace/pubrepo/evidence/03_Data_Sets/ScienceDirect_Search_Exports.zip')
nov={}
for n in zf.namelist():
    if n.endswith('.ris'):
        q=re.search(r'SD_(S\d[a-d])_',n).group(1)
        for rec in zf.read(n).decode('utf-8','ignore').split('\nER  -'):
            ti=re.search(r'^(?:TI|T1)  - (.+)$',rec,re.M); doi=re.search(r'^DO  - (.+)$',rec,re.M); py=re.search(r'^(?:PY|Y1)  - (\d{4})',rec,re.M)
            if ti: nov.setdefault(q,[]).append((rn(ti.group(1)),doi.group(1).strip() if doi else '',py.group(1) if py else ''))
regr={rn(r['title']):r for r in _c.DictReader(open('/home/user/workspace/pubrepo/evidence/03_Data_Sets/Screening_Register_540.csv'))}
cnt={}
for line in open(RR+'live_counts.tsv'):
    k,c,u=line.rstrip('\n').split('\t'); cnt[k]=(c.replace(' results','').replace(' result',''),u)
cnt['S1a']=('205',cnt.get('S1a',('',''))[1])
res=[];titles=[];allnov=set();alllive=set()
for k in qj:
    items=[]
    for f in sorted(_g.glob(RR+f'results/{k}_*.json'),key=lambda x:int(x.split('_')[-1].split('.')[0])): items+=_j.load(open(f))
    N=set(t for t,_,_ in nov[k]); L=set(rn(i['title']) for i in items)
    allnov|=N; alllive|=L
    for r,i in enumerate(items,1):
        t=rn(i['title']); rg=regr.get(t)
        titles.append([k,r,i['title'],i['meta'].split(' | ',1)[-1][:120],'Y' if t in N else 'N',rg['doi'] if rg else '',rg['rid'] if rg else ''])
    res.append([k,len(nov[k]),len(N),cnt[k][0],len(items),len(L),len(N&L),len(N-L),len(L-N),f'shots/{k}_qs.png',cnt[k][1]])
tot=['Total',sum(r[1] for r in res),'', '',sum(r[4] for r in res),'',sum(r[6] for r in res),sum(r[7] for r in res),sum(r[8] for r in res),'','']
res.append(tot)
sheet('Rerun_Results',['Query','Export records (Nov)','Distinct titles in export','Count shown on results page (21 Dec)','Results listed','Distinct titles listed','Titles in both','In export only','In re-run only','Screenshot','Address used'],res,[8,12,12,14,12,12,12,12,12,20,90],'Re-run on 21 Dec 2026 through an institutional sign-in, general box, years 2020-2026, 100 per page, at least 50 s between page loads. Matching by normalised title because results pages show no DOI. The title, abstract and keywords box returned 2 results for S1a and none for S2a.')
sheet('Rerun_Titles',['Query','Rank','Title','Publication line','In November export of this query','DOI (register match)','Register ID'],titles,[8,6,90,60,12,32,10])
eo=[]
for k in qj:
    Lk=set(t[2] and rn(t[2]) for t in titles if t[0]==k)
    seen=set()
    for t,d,y in nov[k]:
        if t not in Lk and t not in seen:
            seen.add(t); rg=regr.get(t)
            eo.append([k,y,d,t,rg['rid'] if rg else '',rg['decision'] if rg else '',rg['final_status'] if rg else ''])
sheet('Rerun_Export_Only',['Query','Year','DOI','Title (normalised)','Register ID','Decision at title/abstract','Final status'],eo,[8,8,34,100,10,10,34])
sheet('Change_Log',['Date','Area','Change'],cl,[14,24,140])
wb.save(TH+'evidence_build/Master_Evidence_Workbook.xlsx')
for r in rob: print(r)
