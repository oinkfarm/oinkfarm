'use strict';
/* Standalone calculator, whole units. No data leaves this page. */
const Pilot=(()=>{
function ratioLabel(a,b){
  if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||a<0||b<=0)return '–';
  if(a===0)return '0';
  const ticks=BigInt(a)*100n/BigInt(b);
  if(ticks===0n)return '<0.01';
  const parts=(ticks%100n).toString().padStart(2,'0').replace(/0+$/,'');
  return (ticks/100n).toString()+(parts?'.'+parts:'');
}
const bounds={
  cases:[1,100000],baseTime:[1,1000000],testTime:[1,1000000],
  baseWrong:[0,100000],testWrong:[0,100000],baseMiss:[0,100000],testMiss:[0,100000],baseWait:[0,100000],testWait:[0,100000],
  volume:[1,100000],reuse:[0,100],hour:[0,1000],run:[0,1000000],start:[0,1000000],months:[1,120],
  beforeLoss:[0,1000000],afterLoss:[0,1000000]
};
function estimate(v){
  for(const [key,[a,b]] of Object.entries(bounds)){
    if(!Number.isSafeInteger(v[key]) || v[key]<a || v[key]>b)
      return {error:key};
  }
  for(const flag of ['matched','sample','safe'])
    if(typeof v[flag]!=='boolean')return {error:flag};
  const correct=kind=>v.cases-v[kind+'Wrong']-v[kind+'Miss']-v[kind+'Wait'];
  const b=correct('base'),t=correct('test');
  if(b<0||t<0)return {error:'counts'};
  const n=t*v.baseTime,d=b*v.testTime;
  const rate=ratioLabel(n,d);
  const gates=[];
  if(!v.matched)gates.push('Use the same independently labelled cases on each side.');
  if(!v.safe)gates.push('Resolve the serious error or missing approval before testing further.');
  if(v.testWait||v.baseWait)gates.push('Follow each pending case through to a decision on both sides.');
  if(v.testWrong>v.baseWrong)gates.push('Wrong actions increased.');
  if(v.testMiss>v.baseMiss)gates.push('Missed requests increased.');
  if(!b)gates.push('The current route has no correct result. Establish a usable baseline.');
  if(!v.sample)gates.push('A stress test cannot establish monthly volume or value. Check a representative sample.');
  // Exact integer scale ensures break-even cannot pass by a rounding error.
  const shift=(v.baseTime-v.testTime)*v.volume;
  const share=shift>0?v.reuse:100;
  const scale=BigInt(v.cases)*6000n*BigInt(v.months);
  const net=BigInt(shift)*BigInt(share)*BigInt(v.hour)*BigInt(v.months)
          +BigInt(v.beforeLoss-v.afterLoss-v.run)*scale
          -BigInt(v.start)*BigInt(v.cases)*6000n;
  const stop=gates.length>0;
  if(b&&n<2*d)gates.push('The comparison falls short of the 2× trial target.');
  if(net<=0n&&v.sample&&v.matched)gates.push('The estimated monthly value is zero or negative.');
  const project=v.sample&&v.matched&&!v.testWait&&!v.baseWait;
  return {base:b,test:t,rb:ratioLabel(b*60,v.baseTime),rt:ratioLabel(t*60,v.testTime),
      rate:v.matched?rate:'–',gates,net:project?Number(net)/Number(scale):null,
      hours:project?shift/(v.cases*60):null,used:project?shift*share/(v.cases*6000):null,
      decision:stop?'Hold the decision':gates.length?'Revise the test':'Try a larger sample'};
}
return {estimate,bounds,ratioLabel};
})();
if(typeof module!=='undefined'&&module.exports)module.exports=Pilot;
