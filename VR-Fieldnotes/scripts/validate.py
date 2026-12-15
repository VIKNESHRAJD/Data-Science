from pathlib import Path
from xml.etree import ElementTree as ET
import re
root=Path(__file__).resolve().parents[1]
for p in (root/'assets').glob('*.svg'):
 tree=ET.parse(p)
 assert tree.getroot().tag.endswith('svg'),p
 assert not any(e.tag.endswith('script') for e in tree.iter()),p
for rel in re.findall(r'src="(assets/[^"?]+)"',(root/'README.md').read_text()):
 assert (root/rel).is_file(),rel
print('SVG XML and README local asset paths: PASS')
