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
test('All 39 slider positions render with descriptions and a verdict. Invalid values throw',()=>{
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
  assert.equal(count,39);
});
