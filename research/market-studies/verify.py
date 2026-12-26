"""Verify the fictional worked examples and reproduce every chart. Python 3.10+."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from itertools import combinations
from math import isclose,fsum
import json
from examples import read
from figures import export

HERE=Path(__file__).resolve().parent

def check(actual,expected):
    if isinstance(expected,(int,float)):
        ok=isclose(actual,expected,rel_tol=1e-10,abs_tol=1e-10)
    else:
        ok=actual==expected
    if not ok:
        raise ValueError(f'Expected {expected!r}, got {actual!r}')

def verify():
    raw=json.loads((HERE/'examples.json').read_text())
    e=read()
    g=e['entry']
    for version,m,w,count,filled in [('all',-4,7,16,12),('sensitivity',-13,-1.5,15,11)]:
        sample=g[version]
        check(sample['path'][-1][1:],(m,w))
        check(sample['difference'],w-m)
        for key,net,taken in [('market',m,count),('wait',w,filled)]:
            check(sample[key]['net'],net)
            check(sample[key]['per_1000'],net/taken)
            check(sample[key]['per_eligible'],net/count)
    for x,y in zip(g['explain'],[21,-4,-7.2,1.2],strict=True):check(x,y)
    check(fsum(g['explain']),g['all']['difference'])
    check(g['blocks'],[6.5,0,6.5,-2])
    check(g['draws'],256)
    check(g['interval'],[-4,26])
    r=e['ranking']
    for method,net,wins,pairs in [('model',-11,4,25),('technical',-4,3,15)]:
        check(r[method]['net'],net)
        check(r[method]['won'],wins)
        check(r[method]['per_1000'],net/6)
        check(r[method]['per_eligible'],net/12)
        check(r[method]['pairs'],pairs)
        check(r[method]['possible'],35)
    check(r['common'],4)
    check(r['combinations'],924)
    check(r['at_or_below'],256)
    check(r['interval'],[-4.0,20/6])
    for original,week,goal in zip(raw['breadth'],e['breadth'],[(18,10,2.5,10.5),(-12,5,-16.5,-10.5)],strict=True):
        check(week['kept']['net'],goal[0])
        check(week['uniform']['net'],goal[1])
        check(week['omit'],list(goal[2:]))
        # Any one item occurs in three of the six possible pairs each day.
        daily=[sum(a+b)/2 for a,b in zip(original['selected'],original['passed'],strict=True)]
        check(week['uniform']['days'],daily)
        for key,net in zip(('kept','uniform'),goal[:2],strict=True):
            check(week[key]['per_1000'],net/10)
            check(week[key]['per_eligible'],net/20)
    x=e['exits']
    for key,net,wins in [('hold',3,6),('twap',2.50,6),('early',-.5,6),('reenter',-.60,5)]:
        for cost,gap,won in [('base',0,wins),('stress',.5,5)]:
            v=x[cost]['policies'][key]
            check(v['net'],net-gap)
            check(v['per_priced'],(net-gap)/10)
            check(v['profitable'],won)
    outcomes=raw['exits']['outcomes']
    check(outcomes['hold'][0]-outcomes['early'][0],2.36)
    check(sum(outcomes['hold'][1:])-sum(outcomes['early'][1:]),1.14)
    with TemporaryDirectory() as name:
        dest=Path(name)
        export(e,dest)
        present=sorted(p.name for p in (HERE/'figures').glob('*.svg'))
        check(len(present),38)
        check(sorted(p.name for p in dest.glob('*.svg')),present)
        for n in present:
            expected=HERE/'figures'/n
            ET.parse(expected)
            if (dest/n).read_bytes()!=expected.read_bytes():
                raise ValueError(f'Chart differs from its source: {n}')
    print('Four fictional examples checked. All 38 SVGs match.')

if __name__=='__main__':verify()
