"""Compute the four worked examples. All inputs in examples.json are invented."""
from pathlib import Path
from itertools import accumulate,combinations,product
from math import ceil,fsum
import json

def central(vals):
    """Middle 95% by the nearest-rank convention, including the endpoints."""
    vals=sorted(vals)
    return [vals[ceil(p*len(vals))-1] for p in (0.025,0.975)]

def summary(vals,n):
    net=round(fsum(vals),8)
    return dict(net=net,filled=n,per_1000=net/n,per_eligible=net/len(vals),won=sum(v>0 for v in vals))

def entry(data):
    market=data['market']
    miss=set(data['missed_attempts'])
    n=len(market)
    assert 0<len(miss)<n and miss<=set(range(1,n+1))
    cost=data['worse_price_per_fill']-data['fee_saved_per_fill']
    wait=[v-cost if i not in miss else 0 for i,v in enumerate(market,1)]
    def sample(drop):
        allowed=[i for i in range(1,n+1) if i!=drop]
        a=[market[i-1] for i in allowed]
        b=[wait[i-1] for i in allowed]
        return dict(market=summary(a,len(a)),wait=summary(b,len(set(allowed)-miss)),
                    difference=fsum(b)-fsum(a),
                    path=list(zip([0]+allowed,accumulate(a,initial=0),accumulate(b,initial=0))))
    g=data['group_size']
    assert n%g==0
    dif=[b-a for a,b in zip(market,wait)]
    blocks=[sum(dif[i:i+g]) for i in range(0,n,g)]
    resamples=[sum(r) for r in product(blocks,repeat=len(blocks))]
    fill=n-len(miss)
    parts=[sum(max(0,-market[i-1]) for i in miss), -sum(max(0,market[i-1]) for i in miss),
           -data['worse_price_per_fill']*fill, data['fee_saved_per_fill']*fill]
    return dict(all=sample(None),sensitivity=sample(data['omit_attempt']),explain=parts,blocks=blocks,
                interval=central(resamples),draws=len(resamples),inputs=data)

def rank(data):
    net=data['net']
    n=data['capacity']
    def shortlist(k):
        order=data[k]
        assert sorted(order)==sorted(net)
        kept=order[:n]
        wins=[i for i,key in enumerate(order) if net[key]>0]
        losses=[i for i,key in enumerate(order) if net[key]<0]
        pairs=sum(w<l for w in wins for l in losses)
        return dict(**summary([v if key in kept else 0 for key,v in net.items()],n),
                    kept=kept,pairs=pairs,possible=len(wins)*len(losses))
    baseline=[sum(t)/n for t in combinations(net.values(),n)]
    model=shortlist('model')
    technical=shortlist('technical')
    return dict(technical=technical,model=model,eligible=len(net),capacity=n,
                common=len(set(model['kept'])&set(technical['kept'])),interval=central(baseline),
                combinations=len(baseline),at_or_below=sum(v<=model['per_1000'] for v in baseline))

def breadth(week):
    peer,passed=week['selected'],week['passed']
    assert len(peer)==len(passed)==5 and all(len(day)==2 for day in peer+passed)
    # Each day has six possible pairs. Keep the same number as the filter on that day.
    other=[sum(map(sum,combinations(a+b,2)))/6 for a,b in zip(peer,passed)]
    chosen=list(map(sum,peer))
    def scores(daily):
        net=sum(daily)
        return dict(net=net,per_1000=net/(2*len(daily)),per_eligible=net/(4*len(daily)),days=daily)
    omit=[sum(chosen)-sum(other)-(a-b) for a,b in zip(chosen,other)]
    return dict(kept=scores(chosen),uniform=scores(other),gap=sum(chosen)-sum(other),omit=[min(omit),max(omit)])

def exits(data):
    out=data['outcomes']
    n=len(out['hold'])
    def test(extra):
        policies={}
        for key,row in out.items():
            assert len(row)==n
            values=[v-extra for v in row]
            net=round(fsum(values),8)
            policies[key]=dict(net=net,per_priced=net/n,profitable=sum(v>0 for v in values))
        return dict(policies=policies)
    return dict(n=n,base=test(0),stress=test(data['extra_cost_per_call']))

def read():
    raw=json.loads(Path(__file__).with_name('examples.json').read_text())
    return dict(entry=entry(raw['entry']),ranking=rank(raw['ranking']),
                breadth=[breadth(w) for w in raw['breadth']],exits=exits(raw['exits']))

if __name__=='__main__':
    print(json.dumps(read(),indent=2))
