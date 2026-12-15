#!/usr/bin/env python3
"""Field Notes: GitHub-compatible SVGs. Public REST + contribution GraphQL; no fabricated activity."""
from pathlib import Path
from html import escape
import datetime as dt, json, math, os, random, urllib.request, collections
ROOT=Path(__file__).resolve().parents[1]; A=ROOT/'assets'; A.mkdir(exist_ok=True)
USER='VIKNESHRAJD'; W=960
BG='#0d1012'; INK='#f3f0e8'; MUT='#a1a9ac'; GRID='#303638'; RED='#ff684e'; GOLD='#f2be54'; GREEN='#81dca6'; BLUE='#76baf9'; VIOLET='#c6a8ff'; CYAN='#66d9d0'; PAL=[RED,GOLD,GREEN,BLUE,VIOLET,CYAN]
SNAPSHOT='DNA-Variant-HMM CGPA VIKNESHRAJD git ML-Algorithms EMJEEKO C-Projects Dual-ASR-Consensus-Engine MachineLearning msc-research-hub EMJEE-KO Searching-Algo ATM-SIMULATOR FERTI Testing-22 geneinsight-ai-cloud Data-Science R-Language-Regression DS VIKNESHRAJ CV vikneshrajd.github.io'.split()
STYLE='''<style>@keyframes assemble{0%{opacity:.05;transform:translate(var(--dx),var(--dy))}24%,92%{opacity:1;transform:translate(0,0)}100%{opacity:.05;transform:translate(var(--dx),var(--dy))}} @keyframes pulse{50%{opacity:.3}} @keyframes dash{to{stroke-dashoffset:-48}} @keyframes scroll{to{transform:translateX(-960px)}} @keyframes step{0%,100%{opacity:.45}30%,75%{opacity:1}} .pixel{animation:assemble 9s infinite both}.pulse{animation:pulse 3s infinite}.flow{animation:dash 2.4s linear infinite}.ticker{animation:scroll 28s linear infinite}.step{animation:step 7s infinite} @media(prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;transform:none!important}}</style>'''
def t(x,y,s,size=14,c=INK,weight=400,extra=''):
 return f'<text x="{x}" y="{y}" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="{size}" font-weight="{weight}" fill="{c}" {extra}>{escape(str(s))}</text>'
def title(x,y,s,size=30,c=INK,extra=''):
 return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="700" fill="{c}" {extra}>{escape(str(s))}</text>'
def r(x,y,w,h,c,e=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {e}/>'
def l(x,y,x2,y2,c=GRID,e=''):return f'<path d="M{x} {y}L{x2} {y2}" stroke="{c}" fill="none" {e}/>'
def dot(x,y,rad,c,e=''):return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}" {e}/>'
def svg(h,name,b):return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" role="img"><title>{escape(name)}</title>{STYLE}<defs><clipPath id="edge"><rect width="960" height="{h}"/></clipPath></defs><rect width="960" height="{h}" fill="{BG}"/><g clip-path="url(#edge)">{b}</g></svg>'
def save(n,h,name,b): (A/n).write_text(svg(h,name,b),encoding='utf-8')
def head(n,caption,accent):return r(24,18,9,9,accent)+t(45,27,n+'   '+caption,12,MUT,600,'letter-spacing="1.5"')+l(24,43,936,43)
G={'V':['10001','10001','10001','10001','01010','01010','00100'],'I':['11111','00100','00100','00100','00100','00100','11111'],'K':['10001','10010','10100','11000','10100','10010','10001'],'N':['10001','11001','10101','10011','10001','10001','10001'],'E':['11111','10000','10000','11110','10000','10000','11111'],'S':['01111','10000','10000','01110','00001','00001','11110'],'H':['10001','10001','10001','11111','10001','10001','10001'],'R':['11110','10001','10001','11110','10100','10010','10001'],'A':['01110','10001','10001','11111','10001','10001','10001'],'J':['00111','00010','00010','00010','10010','10010','01100'],'D':['11110','10001','10001','10001','10001','10001','11110']}
def matrix(text,x,y,step,colors,anim=True):
 b=''; rng=random.Random(44)
 for i,ch in enumerate(text):
  for yy,row in enumerate(G.get(ch,[])):
   for xx,v in enumerate(row):
    if v=='1':
     e=f'class="pixel" style="--dx:{rng.randrange(-70,71)}px;--dy:{rng.randrange(-45,46)}px;animation-delay:{-(i*.037+yy*.023):.2f}s"' if anim else ''
     b+=r(x+(i*6+xx)*step,y+yy*step,step-1.8,step-1.8,colors[i%len(colors)],e)
 return b
def group(n):
 n=n.lower()
 if any(x in n for x in ['dna','gene','asr','research']):return 0
 if any(x in n for x in ['ml','machine','data','regression','ds']):return 1
 if any(x in n for x in ['github.io','emjee','cv','viknesh']):return 2
 return 3
def hero(repos):
 b=head('FIELD NOTES / 01','VIKNESHRAJD • INDIA',RED)+t(936,27,'RESEARCH / ENGINEERING',12,MUT,extra='text-anchor="end"')
 # left identity: warm signal typography, right: astronomical plates, not repeated cards.
 b+=t(24,77,'BEYOND THE KNOWN',14,GOLD,600,'letter-spacing="3"')
 b+=matrix('VIKNESHRAJ D',24,103,8,[RED,RED,RED,GOLD,GOLD,GOLD,GREEN,GREEN,CYAN,CYAN,BLUE,BLUE])
 b+=title(24,203,'AI research & engineering',32)+t(24,230,'M.Sc. Data Science / MBA Systems',15,MUT)+t(24,266,'SASTRA UNIVERSITY',12,BLUE,600,'letter-spacing="1.2"')
 b+=l(24,287,936,287)+t(24,312,'Engineering minds to imagine the unknown and turn imagination into reality.',16,INK)
 b+=l(625,66,625,272)
 # repository star atlas: one node per verified public repo. Four sectors, coloured by field.
 cx,cy=789,168; colors=[CYAN,GOLD,BLUE,VIOLET]; labels=['Research','ML / data','Web / identity','Other']; counts=[0]*4
 for rad in [27,54,81,101]: b+=f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="{GRID}" stroke-dasharray="2 4"/>'
 b+=l(cx-111,cy,cx+111,cy)+l(cx,cy-103,cx,cy+103)
 for n in sorted(repos):
  k=group(n); j=counts[k];counts[k]+=1; angle=(k+.12)*math.pi/2+(j%7)*.18;rad=35+(j%4)*18+(j//7)*3;x=round(cx+math.cos(angle)*rad,2);y=round(cy+math.sin(angle)*rad,2)
  b+=f'<g><title>{escape(n)}</title>'+l(cx,cy,x,y,colors[k],'stroke-opacity=".23"')+dot(x,y,3.3,colors[k],f'class="pulse" style="animation-delay:{-j*.2}s"')+'</g>'
 b+=dot(cx,cy,8,INK)+dot(cx,cy,3,BG)+t(936,78,'REPOSITORY ATLAS',10,MUT,extra='text-anchor="end"')+t(936,271,str(len(repos))+' PUBLIC REPOSITORIES',11,INK,extra='text-anchor="end"')
 save('hero.svg',330,'Vikneshraj D — pixel identity and public repository atlas',b)
def projects(repos):
 b=head('02','PROJECT SPECTRUM',CYAN)
 names=[('GeneInsight AI','DNA-Variant-HMM','Computational genomics',CYAN),('MedSignal','Dual-ASR-Consensus-Engine','Clinical speech intelligence',RED),('VR / Beyond the Known','vikneshrajd.github.io','Web systems and portfolio',BLUE),('ML Foundations','ML-Algorithms','Mathematical experiments',GOLD)]
 d={z['name']:z for z in repos} if repos and isinstance(repos[0],dict) else {}
 for i,(name,repo,field,col) in enumerate(names):
  y=78+i*56;b+=r(24,y-17,4,40,col)+t(41,y-3,f'0{i+1}',13,col,700)+title(79,y,name,23)+t(80,y+19,field,13,MUT)
  if repo in d:
   item=d[repo]; meta=f"{item.get('stargazers_count',0)} stars / {item.get('language') or 'Language not set'}"
  else:meta=repo
  b+=t(936,y,meta,12,col,extra='text-anchor="end"')+l(24,y+29,936,y+29)
 save('projects.svg',305,'Featured public repositories; repository metadata updates on refresh',b)
def exploration():
 b=head('04','RESEARCH IN MOTION',GOLD)
 rows=[('01','GENERATIVE INTELLIGENCE','Agents • LLMs • RAG • neuro-symbolic AI',RED),('02','DEEP LEARNING','Transformers • hybrid networks • state space models',GOLD),('03','PROBABILISTIC MODELS','HMM • DBN • Kalman filters • calibration',CYAN),('04','SCIENTIFIC COMPUTING','Genomics • bioacoustics • healthcare AI',GREEN),('05','DATA ENGINEERING','Automated pipelines • reproducibility • local AI',BLUE)]
 for i,(num,a,d,col) in enumerate(rows):
  y=72+i*53;b+=t(24,y+8,num,13,col)+dot(69,y+1,4,col,'class="pulse"')+l(69,y+10,69,y+44,col,'stroke-dasharray="2 3" class="flow"') if i<4 else t(24,y+8,num,13,col)+dot(69,y+1,4,col)
  b+=title(91,y+6,a,18,col)+t(91,y+26,d,13,INK)+l(91,y+36,936,y+36)
  # oscillograph glyphs, conceptual not measured
  points=' '.join(f'{720+j*8},{y+4+round(8*math.sin(j*.7+i)*math.sin(j*.35),2)}' for j in range(24))
  b+=f'<polyline points="{points}" stroke="{col}" stroke-width="1.4" fill="none" opacity=".65"/>'
 save('exploring.svg',342,'Research interests, animated timeline',b)
def skills():
 b=head('03','TECHNOLOGY / SPECTRUM',BLUE)
 rows=[('LANGUAGES','Python / R / C / C++ / SQL / JavaScript',GOLD),('INTELLIGENCE','PyTorch / TensorFlow / scikit-learn / Hugging Face',RED),('SCIENCE','NumPy / Pandas / SciPy / Jupyter / Streamlit',GREEN),('SYSTEMS','Docker / Git / Linux / SQLite / Oracle',BLUE)]
 for i,(label,body,col) in enumerate(rows):
  y=77+42*i;b+=r(24,y-10,7,7,col)+t(43,y,label,12,col,700)+t(245,y,body,15,INK)+l(24,y+17,936,y+17)
 b+=r(0,235,960,40,'#181d1e')+'<g class="ticker">'
 for j in range(2):
  for i,(s,col) in enumerate([('PYTHON',GOLD),('PYTORCH',RED),('NUMPY',GREEN),('DOCKER',BLUE),('GIT',VIOLET),('SQL',CYAN)]):b+=t(24+j*960+i*160,260,s,17,col,700)
 b+='</g>';save('skills.svg',275,'Technology spectrum and animated marquee',b)
def pipeline():
 b=head('05','FROM DATA TO EVIDENCE',VIOLET)
 xs=[86,244,402,560,718,876]; labels=['Data','Features','Model','Uncertainty','Evaluation','Application']; cols=[BLUE,GREEN,RED,GOLD,VIOLET,CYAN]
 for i,(x,name,col) in enumerate(zip(xs,labels,cols)):
  if i<5:b+=l(x+38,117,xs[i+1]-38,117,col,'stroke-dasharray="4 8" class="flow" stroke-width="2"')
  b+=f'<g class="step" style="animation-delay:{-i*.7}s">'
  if i==0:
   for a in range(6):
    for z in range(5):b+=r(x-28+a*10,92+z*10,7,7,col,f'opacity="{.25+(a+z)%4*.2}"')
  elif i==1:
   for a in range(5):b+=l(x-30,94+a*11,x+30,94+a*11,col,'stroke-width="3"')
  elif i==2:
   for a in range(3):
    for z in range(3):b+=l(x-25,94+a*22,x+25,94+z*22,col,'stroke-opacity=".4"')
   for a in range(3):b+=dot(x-25,94+a*22,4,col)+dot(x+25,94+a*22,4,col)
  elif i==3:
   points=' '.join(f'{x-35+j*2},{145-48*math.exp(-((j-17)/8)**2):.1f}' for j in range(36));b+=f'<polyline points="{points}" stroke="{col}" fill="none" stroke-width="2"/>'
  elif i==4:
   for a,h in enumerate([12,25,35,48,40]):b+=r(x-28+a*12,146-h,8,h,col)
  else:b+=r(x-32,92,64,51,'none',f'stroke="{col}" stroke-width="2"')+l(x-32,104,x+32,104,col)+l(x-20,116,x+19,116,col)+l(x-20,128,x+8,128,col)
  b+='</g>'+t(x,174,name,13,INK,600,'text-anchor="middle"')
 b+=t(24,207,'CONCEPTUAL PIPELINE • not a live training run',11,MUT)
 save('pipeline.svg',224,'Conceptual AI research pipeline',b)
def quote():
 # Original closing text, not fabricated attributed quotation.
 b=head('08','NOTE TO SELF',RED)+title(24,87,'Learn. Research. Experiment. Build.',30)+t(24,115,'— VIKNESHRAJ D / personal philosophy',13,MUT)+r(24,139,12,3,RED,'class="pulse"')
 save('quote.svg',157,'Personal research philosophy',b)
def api(path,token=None,payload=None):
 h={'User-Agent':'VR-field-notes','Accept':'application/vnd.github+json'}
 if token:h['Authorization']='Bearer '+token
 if payload:h['Content-Type']='application/json'
 req=urllib.request.Request('https://api.github.com'+path,headers=h,data=json.dumps(payload).encode() if payload else None)
 with urllib.request.urlopen(req,timeout=45) as response:return json.load(response)
def fetch(token):
 user=api('/users/'+USER,token);repos=[];page=1
 while True:
  batch=api(f'/users/{USER}/repos?type=owner&per_page=100&page={page}',token);repos.extend(z for z in batch if not z['private']);page+=1
  if len(batch)<100:break
 q='query($login:String!){user(login:$login){contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}}}}'
 result=api('/graphql',token,{'query':q,'variables':{'login':USER}})
 if result.get('errors'):raise RuntimeError('Contribution query failed; keep previous data')
 return user,repos,result['data']['user']['contributionsCollection']
def dashboard(data):
 b=head('06','ACTIVITY / GITHUB',RED)
 if data is None:
  b+=title(24,88,'Live activity awaits first refresh.',30)+t(24,118,'No fabricated commits, streaks or language percentages.',15,MUT)+t(24,147,'Run the included GitHub Actions workflow to populate this panel.',13,GOLD)
  save('activity.svg',172,'GitHub activity pending first successful API refresh',b);return
 user,repos,co=data;cal=co['contributionCalendar'];weeks=cal['weeks'];days=sorted((d for w in weeks for d in w['contributionDays']),key=lambda d:d['date']); vals=[sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks]
 streak=longest=run=0
 for d in days:
  run=run+1 if d['contributionCount'] else 0;longest=max(longest,run)
 for d in reversed(days[:-1] if days and not days[-1]['contributionCount'] else days):
  if not d['contributionCount']:break
  streak+=1
 metrics=[('REPOS',len(repos)),('STARS',sum(z['stargazers_count'] for z in repos)),('FOLLOWERS',user['followers']),('CONTRIB.',cal['totalContributions']),('COMMITS',co['totalCommitContributions']),('PR / ISSUES',f"{co['totalPullRequestContributions']}/{co['totalIssueContributions']}")]
 for i,(s,v) in enumerate(metrics):
  x=24+i*155;b+=t(x,71,s,11,MUT)+title(x,109,f'{v:,}' if isinstance(v,int) else v,30,PAL[i])
 b+=l(24,126,936,126)+t(24,152,'WEEKLY CONTRIBUTIONS / LAST YEAR',12,MUT)+t(936,152,f'STREAK {streak}D  /  MAX {longest}D',12,GOLD,extra='text-anchor="end"')
 w=912/max(len(vals),1);mx=max(vals+[1]);
 for i,v in enumerate(vals):
  k=math.ceil(v/mx*24)
  for j in range(k):b+=r(round(24+i*w,2),263-j*4,round(max(w-3,1),2),2.8,RED if j<16 else GOLD)
 b+=l(24,269,936,269)+t(24,292,'CONTRIBUTION CALENDAR',12,MUT)
 pal=['#242b2c','#314d45','#427b67','#75b78a','#b9ef9d'];m=max([d['contributionCount'] for d in days]+[1]);
 for i,week in enumerate(weeks):
  for d in week['contributionDays']:
   v=d['contributionCount'];k=0 if not v else min(4,1+int(4*v/m));b+=f'<g><title>{d["date"]}: {v}</title>'+r(round(24+i*w,2),304+d['weekday']*15,round(max(w-3,1),2),12,pal[k])+'</g>'
 b+=t(24,430,'PUBLIC REPO LANGUAGES / COUNT',12,MUT);langs=collections.Counter(z['language'] for z in repos if z['language']);total=sum(langs.values());x=24
 for i,(name,v) in enumerate(langs.most_common(7)):
  ww=912*v/max(total,1);b+=r(round(x,2),445,round(ww,2),10,PAL[i%6]);x+=ww
 for i,(name,v) in enumerate(langs.most_common(7)):
  b+=t(24+(i%4)*230,478+(i//4)*20,f'{name}: {v}',11,PAL[i%6])
 b+=t(24,530,'Repo counts: current public metadata. Activity: GitHub-visible last-year calendar.',11,MUT)+t(936,548,dt.datetime.now(dt.timezone.utc).strftime('Refreshed %Y-%m-%d UTC'),10,MUT,extra='text-anchor="end"')
 save('activity.svg',566,'GitHub activity from real public metadata and visible contribution calendar',b)
 # isometric original calendar, no fake values
 b=head('07','ISOMETRIC CONTRIBUTION FIELD',GREEN)
 for i,week in enumerate(weeks):
  for d in week['contributionDays']:
   x=52+i*15+d['weekday']*8;y=98+d['weekday']*10+i*1.0;v=d['contributionCount'];h=0 if v==0 else 4+52*v/m;col=pal[0 if not v else min(4,1+int(4*v/m))];x=round(x,2);y=round(y,2)
   b+=f'<g><title>{d["date"]}: {v}</title><path d="M{x} {y-h}l8 -4 8 4 -8 4z" fill="{col}"/><path d="M{x} {y-h}l8 4v{h}l-8 -4z" fill="{col}" opacity=".6"/><path d="M{x+8} {y-h+4}l8 -4v{h}l-8 4z" fill="{col}" opacity=".4"/></g>'
 save('isometric.svg',235,'Isometric visible GitHub contributions',b+t(24,220,'One column per day / height = contribution count',11,MUT))
if __name__=='__main__':
 token=os.getenv('GH_TOKEN');data=fetch(token) if token else None
 if data:
  repos=data[1]; names=[z['name'] for z in repos]
 else:repos=[];names=SNAPSHOT
 hero(names);projects(repos);skills();exploration();pipeline();quote();
 if data or not (A/'activity.svg').exists():dashboard(data)
 if not data and not (A/'isometric.svg').exists():save('isometric.svg',95,'3D contributions pending',head('07','ISOMETRIC CONTRIBUTION FIELD',GREEN)+t(24,71,'Awaiting contribution calendar.',13,MUT))
