#!/usr/bin/env python3
"""Original VR visual system. No external Python dependencies. Public data only."""
from pathlib import Path
from html import escape
import math, random, json, os, urllib.request, datetime, sys
ROOT=Path(__file__).resolve().parents[1]; A=ROOT/'assets'; A.mkdir(exist_ok=True)
BG='#080910'; MUT='#929bb3'; TXT='#f1f1fa'; V='#ab91ff'; C='#6de3ff'; P='#e98aaf'
USER='VIKNESHRAJD'
# Initial snapshot of public repo names verified through the connected GitHub account.
SNAPSHOT='DNA-Variant-HMM CGPA VIKNESHRAJD git ML-Algorithms EMJEEKO C-Projects Dual-ASR-Consensus-Engine MachineLearning msc-research-hub EMJEE-KO Searching-Algo ATM-SIMULATOR FERTI Testing-22 geneinsight-ai-cloud Data-Science R-Language-Regression DS VIKNESHRAJ CV vikneshrajd.github.io'.split()
FONT='ui-monospace, SFMono-Regular, Consolas, monospace'
STYLE='''<style>
@keyframes twinkle{0%,100%{opacity:.38}50%{opacity:1}}
@keyframes flow{to{stroke-dashoffset:-60}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.15}}
@keyframes breathe{0%,100%{opacity:.28}50%{opacity:.9}}
@keyframes reveal{0%{opacity:0}100%{opacity:1}}
@keyframes marquee{0%{transform:translateX(0)}100%{transform:translateX(-1000px)}}
@keyframes sweep{0%{transform:translateX(-150px)}100%{transform:translateX(1100px)}}
.star{animation:twinkle 4s infinite}.flow{animation:flow 5s linear infinite}.cursor{animation:blink 1s step-end infinite}.pulse{animation:breathe 3s infinite}.pixel{animation:reveal 1s both}.marquee{animation:marquee 22s linear infinite}.scan{animation:sweep 8s linear infinite}
@media(prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important}}
</style>'''
def t(x,y,s,size=14,color=TXT,weight='400',extra=''):
 return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}" {extra}>{escape(str(s))}</text>'
def line(x1,y1,x2,y2,c='#303047',extra=''):
 return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" fill="none" {extra}/>'
def rect(x,y,w,h,c,extra=''):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):
 return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" {extra}/>'
def base(h,title,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" role="img"><title>{escape(title)}</title>{STYLE}<defs><radialGradient id="nebula"><stop stop-color="#5a3289" stop-opacity=".52"/><stop offset="1" stop-color="#080910" stop-opacity="0"/></radialGradient><linearGradient id="beam"><stop stop-color="#6de3ff" stop-opacity="0"/><stop offset=".5" stop-color="#6de3ff" stop-opacity=".13"/><stop offset="1" stop-color="#6de3ff" stop-opacity="0"/></linearGradient><clipPath id="clip"><rect x="0" y="0" width="960" height="{h}" rx="12"/></clipPath></defs><rect x=".5" y=".5" width="959" height="{h-1}" rx="12" fill="{BG}" stroke="#29283b"/><g clip-path="url(#clip)">{body}</g></svg>'
def save(name,h,title,body): (A/name).write_text(base(h,title,body),encoding='utf-8')
def label(n,title): return t(30,34,f'{n} / {title.upper()}',13,C,'600', 'letter-spacing="2"')+line(30,49,930,49)
# Dot-matrix glyphs, designed for the header (not a font dependency).
G={ 'V':['10001','10001','10001','10001','10001','01010','00100'], 'I':['11111','00100','00100','00100','00100','00100','11111'], 'K':['10001','10010','10100','11000','10100','10010','10001'], 'N':['10001','11001','10101','10011','10001','10001','10001'], 'E':['11111','10000','10000','11110','10000','10000','11111'], 'S':['01111','10000','10000','01110','00001','00001','11110'], 'H':['10001','10001','10001','11111','10001','10001','10001'], 'R':['11110','10001','10001','11110','10100','10010','10001'], 'A':['01110','10001','10001','11111','10001','10001','10001'], 'J':['00111','00010','00010','00010','10010','10010','01100'], 'D':['11110','10001','10001','10001','10001','10001','11110']}
def dots(s,x,y,step=7):
 out=''
 for i,ch in enumerate(s):
  for j,row in enumerate(G.get(ch,[])):
   for k,v in enumerate(row):
    if v=='1': out+=rect(x+(i*6+k)*step,y+j*step,step-1.4,step-1.4,V if j<4 else C,f'rx="1" class="pixel" style="animation-delay:{.02*i+.018*j:.2f}s"')
 return out
def group(name):
 n=name.lower()
 if any(x in n for x in ('dna','gene','asr','research')): return 0
 if any(x in n for x in ('ml','machine','data','regression','ds')): return 1
 if any(x in n for x in ('github.io','emjee','cv','viknesh')): return 2
 return 3
def galaxy(repos):
 b=label('00','BEYOND THE KNOWN')+t(30,83,'VIKNESHRAJD / RESEARCH & ENGINEERING',12,MUT)
 b+='<ellipse cx="718" cy="194" rx="290" ry="190" fill="url(#nebula)"/>'
 rng=random.Random(52)
 for i in range(190):
  x=rng.uniform(505,950); y=rng.uniform(60,335); b+=circ(x,y,rng.choice([.45,.7,1]),rng.choice([V,C,TXT]),f'opacity=".35" class="star" style="animation-delay:{rng.random()*-4:.2f}s"')
 colors=[C,V,P,'#f0bd7a']; counts=[0]*4; pts=[]
 for i in range(4):
  for j in range(74):
   a=i*math.pi/2+j*.050; r=12+j*2.0; x=727+r*math.cos(a)*1.17; y=198+r*math.sin(a)*.68
   b+=circ(x,y,.8,colors[i], 'opacity=".26"')
 for name in sorted(repos):
  k=group(name); j=counts[k]; counts[k]+=1; a=k*math.pi/2+0.55+j*.29; r=45+j*12; x=727+r*math.cos(a)*1.1; y=198+r*math.sin(a)*.69
  pts.append((x,y,k,name))
 for k in range(4):
  p=[v for v in pts if v[2]==k]
  for a,z in zip(p,p[1:]): b+=line(a[0],a[1],z[0],z[1],colors[k],'stroke-opacity=".30" stroke-dasharray="3 5" class="flow"')
 for i,(x,y,k,name) in enumerate(pts): b+=f'<g><title>{escape(name)}</title>'+circ(x,y,7,colors[k],'opacity=".16"')+circ(x,y,2.9,colors[k],f'class="star" style="animation-delay:{-i*.17:.2f}s"')+'</g>'
 b+=circ(727,198,12,TXT,'opacity=".12" class="pulse"')+circ(727,198,3,TXT)
 b+=dots('VIKNESHRAJ D',30,135,6.5)
 b+=t(30,256,'AI / DATA SCIENCE / INTELLIGENT SYSTEMS',13,TXT,'600')+t(30,280,'M.Sc. Data Science  ·  MBA Systems',14,MUT)+t(30,304,'SASTRA University / India',12,MUT)
 b+=line(30,339,930,339)+t(30,362,'Every repository is a star.',12,MUT)+t(930,362,f'{len(repos)} public repositories • '+('live snapshot' if os.getenv('GH_TOKEN') else 'verified snapshot'),11,C,extra='text-anchor="end"')
 save('galaxy.svg',382,'Vikneshraj D: repository galaxy',b)
def projects():
 b=label('02','Featured projects')
 # Original constellation diagrams, not claimed to be project logos.
 entries=[('01','GeneInsight AI','Genomics / CNN + HMM','Explainable variant prediction',C),('02','MedSignal','Clinical speech / dual ASR','Uncertainty-aware consensus',V),('03','DataPilot AI','Agentic AI / research automation','Dataset and agent workflows',P),('04','Aquatic AI','Bioacoustics / deep learning','Marine mammal audio classification','#f0bd7a'),('05','VR / Beyond the Known','Portfolio / web systems','Interactive research identity',C),('06','ML Foundations','Mathematics / machine learning','Algorithms and experiments',V)]
 for i,(n,name,sub,desc,col) in enumerate(entries):
  y=83+i*62; b+=circ(49,y,5,col)+circ(49,y,12,col,'opacity=".10" class="pulse"')
  if i<5:b+=line(49,y+10,49,y+52,'#38354e','stroke-dasharray="3 4" class="flow"')
  b+=t(76,y+5,n,12,col)+t(113,y+4,name,21,TXT,'600')+t(113,y+25,sub,12,MUT)+t(930,y+4,desc,13,col,extra='text-anchor="end"')
  if i<5:b+=line(110,y+38,930,y+38,'#202031')
 save('projects.svg',454,'Featured research project index',b)
def skills():
 b=label('03','Technical skills / orbit')
 cx,cy=480,184
 for r in [48,92,133]: b+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*1.65}" ry="{r*.76}" stroke="#37334f" fill="none" stroke-dasharray="3 6" class="flow"/>'
 b+=circ(cx,cy,33,V,'opacity=".13" class="pulse"')+t(cx,cy+5,'AI',25,C,'700','text-anchor="middle"')
 nodes=[('Python',150,107),('PyTorch',319,75),('TensorFlow',640,75),('Scikit-learn',805,107),('NumPy',145,223),('Pandas',300,280),('Docker',650,280),('Git / Linux',805,223),('SQL',480,308)]
 for i,(name,x,y) in enumerate(nodes):
  col=[C,V,P][i%3]; b+=line(cx,cy,x,y,col,'stroke-opacity=".32" stroke-dasharray="2 6" class="flow"')+circ(x,y,5,col,'class="star"')+t(x,y-13,name,13,TXT,'500','text-anchor="middle"')
 b+='<g class="marquee">'
 for j in range(3):b+=t(30+j*1000,354,'PYTHON  /  PYTORCH  /  HUGGING FACE  /  OLLAMA  /  NUMPY  /  JUPYTER  /  DOCKER  /  GIT',15,C,'600')
 b+='</g>'; save('skills.svg',376,'Animated technology orbit and marquee',b)
def exploring():
 b=label('04','Currently exploring / research signal')
 rows=[('01','Agentic AI','Autonomous agents · LLMs · RAG'),('02','Deep learning','Transformers · hybrid architectures · vision'),('03','Probabilistic intelligence','HMM · DBN · Kalman filters · uncertainty'),('04','Scientific AI','Genomics · bioacoustics · healthcare AI'),('05','Data engineering','Automated pipelines · reproducible ML')]
 for i,(n,a,d) in enumerate(rows):
  y=88+i*46; b+=circ(40,y-4,4,[C,V,P,C,V][i],'class="pulse"')+t(57,y,n,12,MUT)+t(95,y,a,17,TXT,'600')+t(405,y,d,14,MUT)
  if i<4:b+=line(40,y+13,930,y+13,'#242337')
 b+=rect(0,320,110,2,'url(#beam)','class="scan"')+t(30,328,'RESEARCH IN PROGRESS',11,C)+rect(217,317,8,12,C,'class="cursor"')
 save('exploring.svg',350,'Current research interests',b)
def pipeline():
 b=label('05','Under the hood / research workflow')
 xs=[110,295,480,665,850]; names=['DATA','REPRESENT','MODEL','VALIDATE','DEPLOY']; subs=['Collect / audit','Extract features','Learn patterns','Evaluate / calibrate','Research interface']
 for i,x in enumerate(xs):
  if i<4:b+=line(x+59,124,xs[i+1]-59,124,V,'stroke-dasharray="4 5" class="flow" stroke-width="2"')
  b+=rect(x-68,83,136,83,'#101320','rx="8" stroke="#35314d"')+t(x,118,names[i],15,C,'700','text-anchor="middle"')+t(x,144,subs[i],10,MUT,extra='text-anchor="middle"')
 b+=t(30,203,'DATA / MATHEMATICS / INTELLIGENCE / EVIDENCE',13,TXT,'500')+t(930,203,'conceptual workflow',11,MUT,extra='text-anchor="end"')
 save('pipeline.svg',224,'Animated conceptual research pipeline',b)
def graphql(token):
 query='''query($login:String!){user(login:$login){repositories(first:100,privacy:PUBLIC,ownerAffiliations:[OWNER],isFork:false){nodes{name stargazerCount primaryLanguage{name color}} pageInfo{hasNextPage}} contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}'''
 req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':os.getenv('PROFILE_USER',USER)}}).encode(),headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'VR-profile-generator'})
 with urllib.request.urlopen(req,timeout=40) as res: data=json.load(res)
 if data.get('errors'): raise RuntimeError('GitHub GraphQL returned errors; no assets updated')
 return data['data']['user']
def dashboard(data):
 b=label('06','GitHub observatory / activity')
 if not data:
  b+=t(30,96,'AWAITING FIRST GITHUB ACTIONS RUN',22,TXT,'600')+t(30,126,'The live chart will be drawn from your contribution calendar.',15,MUT)+t(30,154,'No synthetic counts or sample activity are displayed.',14,C)
  save('activity.svg',180,'Live contribution data pending first workflow run',b);return
 co=data['contributionsCollection']; cal=co['contributionCalendar']; repos=data['repositories']['nodes']; weeks=cal['weeks']; vals=[sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks]; maxv=max(vals+[1]); metrics=[('CONTRIBUTIONS',cal['totalContributions']),('COMMITS',co['totalCommitContributions']),('PULL REQUESTS',co['totalPullRequestContributions']),('ISSUES',co['totalIssueContributions'])]
 for i,(name,num) in enumerate(metrics):
  x=30+i*232;b+=t(x,83,name,11,MUT)+t(x,123,f'{num:,}',34,[C,V,P,C][i],'700')
 b+=line(30,142,930,142)+t(30,165,'WEEKLY CONTRIBUTIONS / LAST YEAR',12,MUT)
 w=880/max(len(vals),1)
 for i,v in enumerate(vals):
  h=100*v/maxv;b+=rect(40+i*w,281-h,max(1,w-3),max(1,h),V if i%2 else C,'rx="1"')
 b+=line(30,284,930,284)+t(30,315,'CONTRIBUTION HEATMAP',12,MUT)
 m=max([d['contributionCount'] for week in weeks for d in week['contributionDays']]+[1]); pal=['#1d2030','#35305c','#6551a5','#977af0','#c4b2ff']
 for i,week in enumerate(weeks):
  for d in week['contributionDays']:
   k=d['contributionCount']; level=0 if not k else min(4,1+int(4*k/m)); b+=f'<g><title>{escape(d["date"])}: {k}</title>'+rect(40+i*w,330+d['weekday']*15,min(w-3,13),12,pal[level],'rx="2"')+'</g>'
 b+=t(30,455,'Last-year GitHub contribution calendar · visible data',12,MUT)+t(930,455,datetime.datetime.now(datetime.timezone.utc).strftime('Updated %Y-%m-%d UTC'),11,C,extra='text-anchor="end"')
 save('activity.svg',476,'Actual GitHub activity: weekly bars and contribution heatmap',b)
if __name__=='__main__':
 token=os.getenv('GH_TOKEN'); data=graphql(token) if token else None
 repos=[r['name'] for r in data['repositories']['nodes']] if data else SNAPSHOT
 galaxy(repos); projects(); skills(); exploring(); pipeline(); dashboard(data)
