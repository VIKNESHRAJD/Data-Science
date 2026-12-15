import tempfile, unittest, datetime as dt
from pathlib import Path
from xml.etree import ElementTree as ET
import generate as g
class GenerateTests(unittest.TestCase):
 def test_render_fixture(self):
  old=g.A
  try:
   with tempfile.TemporaryDirectory() as tmp:
    g.A=Path(tmp)
    days=[{'date':(dt.date(2026,1,4)+dt.timedelta(days=i)).isoformat(),'weekday':i%7,'contributionCount':i%5} for i in range(364)]
    weeks=[{'contributionDays':days[i:i+7]} for i in range(0,len(days),7)]
    co={'totalCommitContributions':42,'totalPullRequestContributions':2,'totalIssueContributions':3,'contributionCalendar':{'totalContributions':sum(d['contributionCount'] for d in days),'weeks':weeks}}
    repos=[{'name':'DNA-Variant-HMM','stargazers_count':3,'language':'Python'}]
    g.hero([r['name'] for r in repos]);g.projects(repos);g.dashboard(({'followers':1},repos,co));g.skills();g.exploration();g.pipeline();g.quote()
    for path in g.A.glob('*.svg'):ET.parse(path)
    text=(g.A/'activity.svg').read_text();self.assertIn('WEEKLY CONTRIBUTIONS',text);self.assertIn('Python: 1',text)
    self.assertIn('Isometric visible GitHub contributions',(g.A/'isometric.svg').read_text())
  finally:g.A=old
 def test_no_fake_counts(self):
  old=g.A
  try:
   with tempfile.TemporaryDirectory() as tmp:
    g.A=Path(tmp);g.dashboard(None);self.assertIn('awaits first refresh',(g.A/'activity.svg').read_text())
  finally:g.A=old
if __name__=='__main__':unittest.main()
