/* Synthetic demonstrations. No account data, third-party code or network calls.
   All six models also run from Node. Positive and negative labels use account units. */
(function(){
'use strict';
const settings = {
  funding:[0,8,4], fees:[0,6,3], drawdown:[88,102,90], filters:[3,10,8],
  depth:[1,13,10], misses:[-8,8,-7]
};
const sign = n => n>0?'+'+n:String(n).replace('-','−');
function maxDrop(values) {
  let peak=values[0], drop=0;
  for (const n of values) { peak=Math.max(peak,n); drop=Math.max(drop,peak-n); }
  return drop;
}
function compute(key,n){
  const [min,max]=settings[key];
  if (!Number.isInteger(n) || n<min || n>max) throw Error('Unexpected control value');
  if (key==='funding'){
    const a=10-3*Number(n>=2), b=10-3*Number(n>=6);
    return {a,b,gap:b-a,ready:n>=6, net:n>=6?b-a:null, value:n+' min',
      stats:[['A',a,'solid'],['B',b,'dash'],['Apparent lead',b-a]],
      verdict:n<2?'Wait for both receipts.':n<6?'Wait for B’s receipt.':'Both posted. It’s a tie.'};
  }
  if(key==='fees'){
    const turnover=[2,4,6,8];
    const net=turnover.map(t=>12-t*n);
    const median=(net[1]+net[2])/2;
    const wins=net.filter(x=>x>0).length;
    return {turnover,net,median,wins,value:n+' bp',
      stats:[['Gross each','+12'],['Median net',sign(median)]],
      verdict:(wins===1?'1 of 4 stays positive.':wins+' of 4 stay positive.')};
  }
  if(key==='drawdown'){
    const closed=[100,104,104,104,102,106], marked=[100,104,n,102,102,106];
    const dc=maxDrop(closed),dm=maxDrop(marked);
    return {closed,marked,dc,dm,value:String(n),stats:[['Closed drop',dc,'dash'],['Marked drop',dm,'solid']],
      verdict:dm===dc?'The drawdowns match.':dm===dc+1?'1 unit was hidden.':(dm-dc)+' units were hidden.'};
  }
  if(key==='depth'){
    const limit=101,asks=[[100,3],[101,4],[102,6]];
    let need=n,cost=0;
    const take=[];
    for(const [price,size] of asks){
      const qty=price<=limit?Math.min(size,need):0;
      take.push(qty);
      need-=qty;
      cost+=qty*price;
    }
    const covered=n-need;
    return {limit,asks,take,cost,covered,short:need,value:String(n),
      stats:[['Covered',covered],['Shortfall',need]],
      verdict:need?need===1?'The eighth unit is too expensive.':need+' units are beyond the limit.':'The displayed size is enough.'};
  }
  if(key==='misses'){
    // Last item awaits a cash receipt. A verified skip is zero. An unknown stays null.
    const all=[['Both filled',6,5],['Price skip',-4,0],['Account skip',n,0],['Pending',2,null]];
    const paired=all.filter(([,a,b])=>a!==null && b!==null);
    const rows=paired.map(([reason,a,b])=>[reason,a,b,b-a]);
    const gap=rows.reduce((s,r)=>s+r[3],0);
    const price=rows.filter(([reason])=>reason==='Price skip').reduce((s,r)=>s+r[3],0);
    return {rows,gap,price,unknown:all.length-paired.length,value:sign(n),
      stats:[['Price skip',sign(price)],['Total gap',sign(gap)]],
      verdict:gap<0?'The account trails despite the price skip.':gap===0?'A tie, even with +4 from the price skip.':gap===price?'The other two effects cancel.':'The price skip accounts for +4.'};
  }
  // The range of B is known before choosing. The payoffs never enter the ranking.
  const a=2/4, b=3/n, pick=a<b?'A':b<a?'B':null;
  const outcome={A:5,B:-2};
  return {a,b,pick,net:pick?outcome[pick]:null,value:String(n),
    stats:[['Raw pick','A · +5'],['Scaled pick',pick?pick+' · '+sign(outcome[pick]):'Tie']],
    verdict:pick==='A'?'Both rules choose A.':pick==='B'?'Scaling switches the pick to B.':'Tie. A rule for ties is missing.'};
}

const ink='#091b57', blue='#103ff4';
const line=(points,style='')=>`<path d="${points}" fill="none" stroke="${ink}" stroke-width="1.5" ${style}/>`;
const tag=(x,y,t,align='middle',attrs='')=>`<text x="${x}" y="${y}" text-anchor="${align}" ${attrs}>${t}</text>`;
const fill=(d)=>`<path d="${d}" fill="url(#shade)"/>`;
const plot=(pts,kind='solid')=>`<path d="M${pts.map(p=>p.join(' ')).join('L')}" stroke="${kind==='solid'?blue:ink}" stroke-width="5.3" stroke-linejoin="round" fill="none" ${kind==='dash'?'stroke-dasharray="14 8"':''}/>`;
function axes(xt,yt,title,xlabel='Time (minutes)') {
  return line('M80 14V200H687')+xt.map(([x,v])=>line('M'+x+' 200v8')+tag(x,232,v)).join('')+
    yt.map(([y,v])=>line('M72 '+y+'h8')+tag(68,y+7,v,'end')).join('')+
    tag(0,0,title,'middle','class="axis" transform="translate(15 108) rotate(-90)"')+
    tag(380,261,xlabel,'middle','class="axis"');
}
function chart(key,n,m){
  let body='', label='';
  if (key==='funding'){
    const now=80+n*75;
    body=fill('M230 46H530V166H230Z')+axes([0,2,4,6,8].map(x=>[80+75*x,x]),[[46,10],[166,7]],'Posted balance')+
      plot([[80,46],[230,46],[230,166],[680,166]])+plot([[80,46],[530,46],[530,166],[680,166]],'dash')+
      `<path d="M${now} 22V190" stroke="${blue}" stroke-width="2.3"/>`;
    label=`A posts a debit of 3 at minute 2. B posts it at minute 6. At minute ${n} the balances are ${m.a} and ${m.b}.`;
  } else if (key==='drawdown'){
    const y=v=>190-(v-88)*9;
    const coords=a=>a.map((v,i)=>[80+i*120,y(v)]);
    body=fill(`M200 ${y(104)}H440L560 ${y(102)}H440L320 ${y(n)}Z`)+
      axes([0,2,4,6,8,10].map(v=>[80+v*60,v]),[88,94,100,106].map(v=>[y(v),v]),'Account units')+
      plot(coords(m.marked))+plot(coords(m.closed),'dash');
    label=`Both finish at 106. Closed balances fall 2 from peak. Including the open position low of ${n}, equity falls ${m.dm}.`;
  } else if (key==='fees'){
    const y=v=>80-3*v;
    const ticks=m.turnover.map((t,i)=>[155+i*150,t]);
    body=axes(ticks,[[44,12],[80,0],[116,'−12'],[152,'−24'],[188,'−36']],'Net units','Turnover (× 10,000 units)')+
      line('M80 80H687')+m.net.map((v,i)=>{
        const x=ticks[i][0];
        return `<rect x="${x-43}" y="${Math.min(y(v),80)}" width="86" height="${Math.max(Math.abs(v*3),1)}" fill="${v<0?'url(#negative)':blue}"/>`+
          tag(x,v<0?69:Math.max(y(v)-8,17),sign(v));
      }).join('');
    label=`At ${n} basis points per unit of turnover, the four net results are ${m.net.join(', ')}.`;
  } else if (key==='depth'){
    const x=i=>14+52*i;
    body=tag(12,27,'Visible offers','start','class="axis"')+tag(688,27,'Buy limit 101','end','font-weight="700"');
    let offset=0;
    for(const [price,qty] of m.asks){
      const included=price<=m.limit;
      body+=tag(x(offset+qty/2)-3,81,qty+' at '+price);
      for(let i=0;i<qty;i++){
        const color=offset+i>=n?'#ccd8f0':included?blue:'url(#negative)';
        body+=`<rect x="${x(offset+i)}" y="106" width="46" height="65" fill="${color}"/>`;
      }
      offset+=qty;
    }
    body+=line(`M${x(7)-3} 51V184`,'stroke-dasharray="6 5"')+
      line(`M14 182v13H${x(n)-6}v-13`)+
      tag(14,242,'Requested '+n,'start','font-weight="700"')+tag(684,242,'Within limit 7','end','class="axis"');
    label=`Offers are 3 at 100, 4 at 101, 6 at 102. Buy limit 101. Of ${n} requested, ${m.covered} are within the limit. Short by ${m.short}.`;
  } else if (key==='misses'){
    const cols=[12,332,508,687];
    const tableRow=(values,y,attr='')=>values.map((v,i)=>tag(cols[i],y,v,i?'end':'start',attr)).join('');
    body=tableRow(['Decision','Base','Guarded','Gap'],28,'class="axis"')+line('M12 47H686');
    m.rows.forEach(([why,a,b,d],i)=>{
      const y=86+55*i;
      if(i===1)body+='<rect x="0" y="105" width="698" height="53" fill="#d2e0ff"/>';
      body+=tableRow([why,sign(a),sign(b),sign(d)],y,i===1?'fill="#1033c2" font-weight="760"':'');
    });
    body+=line('M12 215H686')+tag(12,255,'3 of 4 paired','start','font-weight="700"')+tag(687,255,'1 receipt pending','end','class="axis"');
    label='Guarded minus base. '+m.rows.map(([reason,a,b,d])=>reason+' '+b+' minus ('+a+') gives '+d+'.').join(' ')+' One pending receipt is excluded.';
  } else {
    body=tag(18,30,'Lower score wins','start','class="axis"')+tag(676,30,'Size ÷ range','end','class="axis"')+
      [[m.a,'A','2 ÷ 4'],[m.b,'B','3 ÷ '+n]].map(([v,name,expr],i)=>{
        const y=77+i*94;
        return tag(18,y+10,name,'start','font-weight="700"')+tag(126,y+10,expr,'end')+
          `<rect x="151" y="${y-13}" width="${v*427}" height="31" fill="${name===m.pick?blue:'url(#negative)'}"/>`+
          tag(680,y+10,v.toFixed(3),'end');
      }).join('')+line('M18 224H684')+tag(20,257,'Outcomes after the decision','start','class="axis"')+tag(680,257,'A +5     B −2','end','font-weight="700"');
    label=`A has raw size 2, B has raw size 3. Scaled scores ${m.a} and ${m.b.toFixed(3)}. ${m.verdict}`;
  }
  return `<svg viewBox="0 0 704 271" role="img" aria-label="${label}" xmlns="http://www.w3.org/2000/svg"><defs>${['shade','negative'].map((id,i)=>`<pattern id="${id}" patternUnits="userSpaceOnUse" width="${i?9:16}" height="${i?9:16}" patternTransform="rotate(42)"><path d="M0 0V16" stroke="${i?ink:'#bed0ff'}" stroke-width="${i?8:4}"/></pattern>`).join('')}</defs>${body}</svg>`;
}
function frame(key,n){
  const model=compute(key,n);
  const stats=model.stats.map(([name,value,mark])=>`<span class="${mark||''}">${name} <b>${value}</b></span>`).join('');
  return {chart:chart(key,n,model),stats,value:model.value,verdict:model.verdict};
}
if (typeof module!=='undefined' && module.exports) {
  module.exports={compute,frame,settings,maxDrop};
  if(require.main===module) console.log(JSON.stringify(Object.fromEntries(
    Object.entries(settings).map(([k,[min,max,initial]])=>[k,{min,max,initial,...frame(k,initial)}]))));
  return;
}
const el=id=>document.getElementById(id);
const range=el('assumption'), key=range.dataset.model;
const [min,max,initial]=settings[key];
function update(n) {
  const view=frame(key,n);
  el('plot').innerHTML=view.chart;
  el('readings').innerHTML=view.stats;
  el('reading').textContent=view.value;
  el('verdict').textContent=view.verdict;
  range.setAttribute('aria-valuetext',view.value);
  range.style.setProperty('--pos',(n-min)*100/(max-min)+'%');
}
function restore(){
  const url=new URL(location.href);
  const v=url.searchParams.get('v');
  range.value=v!==null && url.searchParams.getAll('v').length===1 && /^(0|-?[1-9]\d{0,2})$/.test(v) && +v>=min && +v<=max?+v:initial;
  update(+range.value);
}
function changed(){
  const n=+range.value;
  update(n);
  const url=new URL(location.href);
  if(n===initial)url.searchParams.delete('v');else url.searchParams.set('v',n);
  if(location.protocol.startsWith('http'))history.replaceState(null,'',url);
  el('copy-feedback').hidden=true;
  el('copy-link').textContent='Copy link';
}
range.addEventListener('input',changed);
el('start-over').addEventListener('click',()=>{range.value=initial;changed();});
el('copy-link').addEventListener('click',async ()=>{
  const url=new URL(document.querySelector('link[rel="canonical"]').href);
  if(+range.value!==initial) url.searchParams.set('v',range.value);
  try{
    await navigator.clipboard.writeText(url.href);
    el('copy-link').textContent='Copied';
  }catch{
    const input=el('copy-feedback');
    input.hidden=false; input.value=url.href; input.select();
  }
});
window.addEventListener('popstate',restore);
restore();
document.querySelectorAll('[data-enhance]').forEach(e=>e.hidden=false);
})();
