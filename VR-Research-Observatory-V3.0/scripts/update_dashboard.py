"""Build a dashboard from public GitHub endpoints only; no private token required."""
from pathlib import Path
from collections import Counter
from datetime import date, timedelta, datetime, timezone
from html.parser import HTMLParser
from html import escape
import json, urllib.request, re
ROOT=Path(__file__).resolve().parents[1]
USER='VIKNESHRAJD'
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'VR-Public-Profile-Dashboard','Accept':'application/json' if 'api.github.com' in url else 'text/html'})
    with urllib.request.urlopen(req,timeout=25) as r: return r.read().decode()
class Calendar(HTMLParser):
    def __init__(self): super().__init__(); self.days={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs); d=a.get('data-date',''); l=a.get('data-level','')
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}',d) and l in '01234' and len(l)==1: self.days[d]=int(l)
def render(repos=None,days=None,updated=None):
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 350" role="img" aria-label="Public GitHub repository and contribution dashboard"><rect x="1" y="1" width="998" height="348" rx="13" fill="#090c16" stroke="#38304f"/><g font-family="monospace">']
    def txt(x,y,t,size=14,c='#c5cde0',weight='normal'):s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}">{escape(str(t))}</text>')
    txt(25,30,'06 / GITHUB OBSERVATORY',16,'#a78bfa','bold'); txt(25,54,'PUBLIC REPOSITORY TELEMETRY',12,'#8290ab')
    if repos is None: vals=['—']*3; langs=[]
    else:
        own=[r for r in repos if not r.get('fork')]; vals=[len(repos),sum(r.get('stargazers_count',0) for r in repos),sum(r.get('forks_count',0) for r in repos)]; langs=Counter(r.get('language') for r in own if r.get('language')).most_common(5)
    for i,(label,val) in enumerate(zip(['PUBLIC REPOS','REPO STARS','REPO FORKS'],vals)):
        x=25+i*175; s.append(f'<rect x="{x}" y="70" width="160" height="78" rx="6" fill="#121627" stroke="#30264c"/>'); txt(x+12,94,label,11,'#8290ab');txt(x+12,130,val,30,'#bda2ff','bold')
    txt(570,80,'PRIMARY LANGUAGES / OWN REPOS',12,'#7dd3fc')
    if not langs:txt(570,106,'Awaiting public data',12)
    for i,(lang,count) in enumerate(langs):
        y=103+i*16;txt(570,y,lang,11);s.append(f'<rect x="720" y="{y-9}" width="{min(190,190*count/langs[0][1]):.1f}" height="7" rx="2" fill="#a78bfa"/>');txt(930,y,count,11)
    s.append('<path d="M25 165H975" stroke="#30264c"/>');txt(25,187,'CONTRIBUTION SIGNAL / PUBLIC PROFILE',12,'#7dd3fc')
    if days:
        end=max(date.fromisoformat(d) for d in days); start=end-timedelta(days=(end.weekday()+1)%7+52*7); palette=['#20243a','#403269','#664aa3','#9873e4','#c4a4ff']
        for i in range((end-start).days+1):
            d=start+timedelta(days=i); level=days.get(str(d)); x=27+(i//7)*17.8; y=200+(i%7)*15
            if level is not None:s.append(f'<rect x="{x:.1f}" y="{y}" width="12" height="12" rx="2" fill="{palette[level]}"/>')
        txt(25,320,'Less',11,'#8290ab');
        for i,c in enumerate(palette):s.append(f'<rect x="{69+i*15}" y="310" width="10" height="10" rx="2" fill="{c}"/>')
        txt(150,320,'More',11,'#8290ab')
    else:txt(25,230,'Public contribution calendar unavailable until a successful refresh.',14);txt(25,255,'See the native GitHub contribution graph for current activity.',13,'#8290ab')
    txt(570,336,'Updated: '+(updated or 'pending first workflow run'),11,'#8290ab');s.append('</g></svg>');return ''.join(s)
def main():
    repos=[]
    for page in range(1,101):
        batch=json.loads(get(f'https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}'))
        if not isinstance(batch,list):raise ValueError('Unexpected public API response')
        repos.extend(r for r in batch if not r.get('private',True))
        if len(batch)<100:break
    else:raise RuntimeError('Pagination limit exceeded')
    cal=Calendar()
    try:cal.feed(get(f'https://github.com/users/{USER}/contributions'))
    except Exception as exc: print('Calendar unavailable:',exc)
    (ROOT/'assets/dashboard.svg').write_text(render(repos,cal.days,datetime.now(timezone.utc).strftime('%Y-%m-%d UTC')),encoding='utf-8')
if __name__=='__main__':main()
