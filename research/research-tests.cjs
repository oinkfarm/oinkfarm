/* Save alongside research.js. Run with Node 22 or later via node --test research-tests.cjs. */
const test=require('node:test');
const assert=require('node:assert/strict');
const {compute,frame,settings}=require('./research.js');

test('Only compare posted funding after both receipts arrive',()=>{
  for(let n=0;n<=8;n++){
    const events=[[2,-3,0],[6,0,-3]];
    const x=compute('funding',n);
    const [a,b]=events.filter(e=>e[0]<=n).reduce(([a,b],[t,da,db])=>[a+da,b+db],[10,10]);
    assert.deepEqual([x.a,x.b,x.gap,x.net],[a,b,b-a,n<6?null:0]);
  }
});
test('Turnover includes both legs. Zero net does not count as positive',()=>{
  for(let rate=0;rate<=6;rate++){
    const model=compute('fees',rate);
    const outcomes=[10000,20000,30000,40000].map(oneWay=>12-2*oneWay*rate/10000);
    assert.deepEqual(outcomes,model.net);
    assert.equal(model.median,12-5*rate);
    assert.equal(model.wins,[4,4,2,1,1,1,0][rate]);
  }
});
test('Enumerate every peak followed by every trough, including flat paths',()=>{
  function decline(series){
    return Math.max(...series.flatMap((v,i)=>series.slice(i).map(x=>v-x)));
  }
  for(let n=88;n<=102;n++){
    const result=compute('drawdown',n);
    assert.equal(result.dc,decline(result.closed));
    assert.equal(result.dm,decline(result.marked));
    assert.equal(result.dm,104-n);
    assert.equal(result.dc,2);
    assert.equal(result.closed.at(-1),result.marked.at(-1));
  }
});
test('Compare scaled scores by cross multiplication. A tie stays unresolved',()=>{
  for(let n=3;n<=10;n++){
    const m=compute('filters',n);
    const gap=2*n-3*4;
    assert.equal(m.pick,gap<0?'A':gap===0?null:'B');
    assert.equal(m.net,gap<0?5:gap===0?null:-2);
  }
});
test('Check each visible unit at the limit, including the last allowed price',()=>{
  const units=[100,100,100,101,101,101,101,102,102,102,102,102,102];
  for(let n=1;n<=13;n++){
    const m=compute('depth',n), within=units.slice(0,n).filter(p=>p<=101);
    assert.deepEqual(m.asks,[[100,3],[101,4],[102,6]]);
    assert.equal(m.limit,101);
    assert.equal(m.covered,within.length);
    assert.equal(m.short,n-within.length);
    assert.deepEqual(m.take,[100,101,102].map(p=>within.filter(got=>got===p).length));
    assert.equal(m.cost,within.reduce((sum,x)=>sum+x,0));
  }
});
test('Keep the unrelated miss separate and exclude the pair missing a receipt',()=>{
  for(let n=-8;n<=8;n++){
    const m=compute('misses',n);
    assert.equal(m.gap,5-(6-4+n));
    assert.equal(m.price,4);
    assert.equal(m.unknown,1);
    assert.equal(m.rows.length,3);
    assert.deepEqual(m.rows.map(r=>r[3]),[-1,4,0-n]);
    assert.deepEqual(m.rows.map(r=>r[0]),['Both filled','Price skip','Account skip']);
    assert.equal(m.rows.reduce((s,r)=>s+r[3],0),m.gap);
  }
});
test('All 69 slider positions render with descriptions and a verdict. Invalid values throw',()=>{
  let count=0;
  for(const [key,[min,max]] of Object.entries(settings)){
    for(let n=min;n<=max;n++){
      const state=frame(key,n);
      assert.match(state.chart,/role="img" aria-label="[^"]+"/);
      assert.doesNotMatch(JSON.stringify(state),/NaN|undefined|Infinity/);
      assert.ok(state.verdict.length>0);
      count++;
    }
    for(const n of [min-1, min+.1,max+1,NaN])assert.throws(()=>compute(key,n));
  }
  assert.equal(count,69);
});
