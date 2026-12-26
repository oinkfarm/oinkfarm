"""Draw the four fictional teaching examples using Python 3.10+ and the standard library."""
from pathlib import Path
from html import escape
from examples import read
HERE=Path(__file__).resolve().parent
BG='#1d211f'
PAPER='#faf6eb'
WHITE='#f5f2e9'
INK='#1d211f'
COPPER='#f29960'
GRID='#505550'
MUTE='#cbcfc8'
SANS='Helvetica Neue,Arial,sans-serif'
MONO='Menlo,Consolas,monospace'
NAMES=['entry','ranking','breadth','exits']
LABELS=[('hold','Hold'),('twap','TWAP'),('early','Early exit'),('reenter','Re-entry')]
def signed(val,places=2):
    return (f'{val:+,.{places}f}'if val else f'{val:.{places}f}').replace('-','−')

class Image:
    def __init__(self,width,height,desc):
        self.w=width
        self.h=height
        self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="desc"><title id="desc">Illustration with fictional numbers. {escape(desc)}</title><rect width="100%" height="100%" fill="{BG}"/>']
    def label(self,x,y,label,size=14,fill=MUTE,align='start',font=SANS,weight=400):
        self.parts.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{fill}" text-anchor="{align}" font-family="{font}" font-size="{size}" font-weight="{weight}">{escape(str(label))}</text>')
    def line(self,x,y,u,v,fill=GRID,sw=1,dash=''):
        self.parts.append(f'<path d="M{x:.2f},{y:.2f}L{u:.2f},{v:.2f}" fill="none" stroke="{fill}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"'if dash else '')+'/>')
    def dot(self,x,y,r,fill,rect=False):
        if rect:self.box(x-r,y-r,2*r,2*r,fill)
        else:self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}"/>')
    def box(self,x,y,w,h,fill):
        self.parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"/>')
    def curve(self,pts,col,sw,back=False):
        d=' '.join(('M'if i==0 else 'L')+f'{x:.2f},{y:.2f}' for i,(x,y) in enumerate(pts))
        if back:self.parts.append(f'<path d="{d}" fill="none" stroke="{BG}" stroke-width="{sw+1.9}" stroke-linejoin="round"/>')
        self.parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
    def output(self):
        # Keep the disclosure inside the SVG even if it is viewed on its own.
        if self.h>92 and self.w not in (600,308):
            h=self.h+24
            self.parts[0]=self.parts[0].replace(f'0 0 {self.w} {self.h}"',f'0 0 {self.w} {h}"').replace(f'height="{self.h}"',f'height="{h}"',1)
            self.label(self.w-4,h-4,'FICTIONAL EXAMPLE',11.7 if self.w<480 else 13,MUTE,'end',MONO)
        return ''.join(self.parts)+'</svg>\n'


def path_chart(doc,width,mode='primary',form='wide'):
    a=doc['entry']['all'if mode=='primary'else'sensitivity']
    mini=form=='mini'
    cover=form in ('cover','smallcover')
    small=width<480
    h={'wide':326,'medium':255,'phone':218,'cover':268,'smallcover':167,'mini':90}.get(form,320)

    img=Image(width,h,'Cumulative net units for immediate and delayed entry, in order of attempt.')
    x0=9 if mini else (29 if small else 44)
    x1=width-(10 if mini else (59 if small else 95 if cover else 112))
    y0=10 if mini else (12 if small else 16)
    y1=h-(9 if mini else (29 if small else 35))
    low=-8 if (cover or mini) else -16
    high=24
    X=lambda d:x0+(x1-x0)*d/16
    Y=lambda v:y1-(y1-y0)*(v-low)/(high-low)
    if not mini:
        for i in [0,4,8,12,16]:
            img.line(X(i),y0,X(i),y1,GRID,.7)
            img.label(X(i),h-6, 'Start' if i==0 else f'#{i}',12 if small else 14,MUTE,'start' if i==0 else 'end' if i==16 else 'middle')
        for v in range(low,high+1,8):
            img.line(x0,Y(v),x1,Y(v),GRID if v else '#c0c3b9',.8 if v else 1.3)
            img.label(x0-7,Y(v)+4,str(v).replace('-','−'),12 if small else 14,MUTE,'end')
        if mode=='alternate':
            img.line(X(7),y0,X(7),y1,COPPER,1.3,'4 4')
            img.label(X(7)+5,y0+10,'#7 omitted',12 if small else 15,COPPER)
    else:img.line(x0,Y(0),x1,Y(0),'#878e86',.8)
    for i,series,name,color in [(1,'market','Market',WHITE),(2,'wait','Wait',COPPER)]:
        pts=[(X(row[0]),Y(row[i]))for row in a['path']]
        assert all(y0-0.1<=y<=y1+.1 for _,y in pts)
        img.curve(pts,color,1.9 if mini else (1.95 if small else 2.45 if cover else 2.8),i==2)
        x,y=pts[-1]
        if mini:continue
        for j,(xx,yy) in enumerate(pts):
            if j:img.dot(xx,yy,(2.3 if small else 3.2) if xx!=x else (3 if small else 4.5),color,i==1)
        ty=y-(8 if mode=='alternate' and i==1 else 0)
        img.label(x+10,ty-3,name,13 if small else 17 if cover else 18,color,weight=600)
        img.label(x+10,ty+(12 if small else 16),signed(a[series]['net'],1 if mode=='alternate' else 0),13 if small else 16,color,font=MONO)
    return img.output()

def ranking(doc,w,mode='primary',form='wide'):
    d=doc['ranking']
    norm=mode=='primary'
    mini=form=='mini'
    small=w<480
    h=90 if mini else 222 if small else 248 if w<860 else 263
    img=Image(w,h,'Two equally sized shortlists. Both lost money. The model lost more.')
    x0=14 if mini else 3
    x1=w-(12 if mini else 8)
    f='per_1000' if norm else 'per_eligible'
    left=-2 if norm else -1
    x=lambda v:x1+(x1-x0)*v/-left
    if not mini:
        for tick in ([-2,-1.5,-1,-.5,0] if norm else [-1,-.75,-.5,-.25,0]):
            xx=x(tick)
            img.line(xx,12,xx,h-38,GRID if tick else MUTE,1)
            img.label(xx,h-13,str(tick).replace('-','−'),12 if small else 15,MUTE,'start' if tick==left else 'end' if tick==0 else 'middle')
    for i,(k,l,col)in enumerate([('technical','Technical',WHITE),('model','Model',COPPER)]):
        v=d[k][f]
        yy=(20 if i==0 else 52) if mini else (54 if small else 60)+i*(82 if small else 96)
        if not mini:
            img.label(x1-6,yy-12,l,15 if small else 20,col,'end',weight=500)
            img.label(x(v),yy-12,signed(v,3),14.4 if small else 20,col,'end' if i==0 else 'start',font=MONO,weight=600)
        img.box(x(v),yy,x1-x(v),15 if mini else (25 if small else 32),col)
    if mini:img.line(x1,10,x1,h-10,WHITE)
    return img.output()

def breadth(doc,w,mode='primary',form='wide'):
    rows=doc['breadth']
    small=w<480
    mini=form=='mini'
    std=mode=='primary'
    h=90 if mini else (245 if small else 290)
    img=Image(w,h,'Peer filter and same-count comparison. The first week favored agreement. The next week reversed it.')
    baseline= h*.49
    gain=(h*(.38 if mini else .31))/(2 if std else 1)
    y=lambda v: baseline-v*gain
    lef=6 if mini else (28 if std else 37) if small else 46
    right=w-(6 if mini else 12)
    dx=(right-lef)/2
    if not mini:
        for i in [-1,0,1,2]:
            yy=y(i if std else 0.5*i)
            img.line(lef,yy,right,yy,GRID if i else MUTE,1)
            img.label(lef-8,yy+4,str(i if std else i*.5).replace('-','−'),12 if small else 15,MUTE,'end')
        img.line(lef+dx,25,lef+dx,h-32,GRID,.9,'3 4')
    for i,rec in enumerate(rows):
        bw=dx*.285
        mid=lef+dx*(i+.50)
        for j,(k,col)in enumerate([('uniform',WHITE),('kept',COPPER)]):
            v=rec[k]['per_1000'if std else'per_eligible']
            cx=mid+(-.202 if j==0 else .202)*dx
            yy=y(v)
            img.box(cx-bw/2,min(yy,baseline),bw,abs(yy-baseline),col)
            if not mini:
                img.label(cx,yy+(-8 if v>=0 else 17 if small else 24),signed(v,(2 if small else 3)if std else 2),12.4 if small else 17,col,'middle',weight=600)
                img.label(cx,h-28 if small else h-36,'Peers' if j else 'Match',12 if small else 16,col,'middle',weight=500)
        if not mini:img.label(mid,h-6,'First week' if i==0 else 'Next week',13 if small else 16,WHITE,'middle')
    if mini:img.line(lef,baseline,right,baseline,MUTE)
    return img.output()

def exits(doc,w,mode='primary',form='wide'):
    d=doc['exits']
    mini=form=='mini'
    win=mode!='primary'
    small=w<480
    h=90 if mini else 278 if small else 296
    img=Image(w,h+(0 if mini else 32),'Base and stress on the same ten calls. Holding and time-slicing both beat the active exits on cash.')
    if not mini:
        for i,(l,col) in enumerate([('Base',WHITE),('Stress',COPPER)]):
            xx=w-(68 if not i and small else 90 if not i else 4)
            img.dot(xx-(41 if small else 51) - 8*i,14,4.4,col,not i)
            img.label(xx,19,l,13 if small else 16,col,'end',SANS,600)
        img.parts.append('<g transform="translate(0 32)">')
    left=14 if mini else 5 if small else 114
    right=w-(14 if mini else 8 if small else 174)
    lo,hi=(0,8) if win else (-.15,.35)
    f='profitable' if win else 'per_priced'
    X=lambda v: left+(right-left)*(v-lo)/(hi-lo)
    if not mini:
        for tick in ([0,2,4,6,8] if win else [-.10,0,.10,.20,.30]):
            xx=X(tick)
            img.line(xx,42 if small else 13,xx,h-35,GRID if tick else MUTE,1)
            img.label(xx,h-12,str(tick) if win or tick==0 else signed(tick,1),12.8 if small else 15,MUTE,'start'if tick==lo else 'end' if tick>=.3 and not win or tick==hi else 'middle')
    for i,(k,label) in enumerate(LABELS):
        row=15+i*20 if mini else 48+i*59 if small else 30+i*63
        va=d['base']['policies'][k][f]; vb=d['stress']['policies'][k][f]
        fmt=lambda v:str(v)if win else signed(v,2)
        if not mini:
            img.label(3,row-16 if small else row+6,label,14.4 if small else 18,WHITE,weight=500)
            img.label((w-65 if small else w-88),row-16 if small else row+6,fmt(va),13.3 if small else 17,WHITE,'end',MONO)
            img.label(w-4,row-16 if small else row+6,fmt(vb),13.3 if small else 17,COPPER,'end',MONO)
        if not mini and small:img.line(left,row,right,row,GRID,.7)
        # Separate the marks slightly in y for overlapping counts and identical values.
        img.line(X(va),row-1,X(vb),row+1,'#c7c8bd',2.2)
        img.dot(X(va),row-1,3.8 if mini else 5,WHITE,True)
        img.dot(X(vb),row+1,3.4 if mini else 4.5,COPPER)
    if not mini:img.parts.append('</g>')
    return img.output()

def interval_svg(estimate,lo,hi,w,places=2,kind='entry'):
    bounds=max(abs(lo),abs(hi))*1.12
    small=w<480
    h=94 if small else 102
    pad=36 if small else 60
    xm=lambda v: (w/2)+(w/2-pad)*v/bounds
    img=Image(w,h,'Middle 95% of the block resamples. Dot marks the full difference.' if kind=='entry' else 'Middle 95% of all possible six-trade portfolios. Dot marks the model.')
    img.line(pad/2,43,w-pad/2,43,GRID)
    img.line(w/2,13,w/2,74,WHITE,1,'4 3')
    img.label(w/2,h-5,'0',12 if small else 14,MUTE,'middle')
    img.line(xm(lo),43,xm(hi),43,COPPER,3.8)
    for x in [lo,hi]:
        img.line(xm(x),35,xm(x),51,COPPER,2)
        img.label(xm(x),68,signed(x,places),12 if small else 15,WHITE,'middle',MONO)
    img.dot(xm(estimate),43,5.5,WHITE)
    img.label(xm(estimate),23,signed(estimate,places),13 if small else 16,COPPER,'middle',MONO,600)
    return img.output()


def waterfall(doc,w):
    """Running cash difference with an explicit final total. All steps share the same scale."""
    d=doc['entry']; full=d['all']; b=d['explain']; small=w<480
    heights=b
    h=332 if small else 292
    left=5 if small else 200;right=w-(9 if small else 144)
    x=lambda v:left+(right-left)*v/22
    img=Image(w,h,'Net unit attribution. Avoided losses more than offset missed profits. Worse prices on retained size cut that advantage.')
    first=35 if small else 18; step=65 if small else 53
    y=lambda i:first+i*step
    for v in [0,11,22]:
        img.line(x(v),y(0)-7,x(v),y(4)+10,GRID,1)
        img.label(x(v),h-6,('0' if not v else str(v)),12 if small else 14,MUTE,'start' if v==0 else 'end' if v==22 else 'middle')
    start=0
    for i,(lab,n)in enumerate(zip(['Losses avoided','Profits missed','Prices on kept size','Fees on kept size','Net difference'],heights+[full['difference']])):
        if i==4:start=0
        value=start+n
        yy=y(i);col=COPPER if n>0 else WHITE
        if i<4:img.line(x(value),yy+6,x(value),y(i+1)-6,'#979a90',1,'3 4')
        a,z=sorted([x(start),x(value)])
        if z-a>=1:img.box(a,yy-8,z-a,16,col)
        else:img.line(x(value),yy-8,x(value),yy+8,col,1)
        img.line(x(value),yy-10,x(value),yy+10,col,1.7)
        img.label(4,yy-16 if small else yy+6,lab,13 if small else 18,WHITE,weight=600 if i==4 else 400)
        img.label(w-4,yy-16 if small else yy+6,signed(n),13 if small else 17,col,'end',MONO,600 if i==4 else 400)
        start=value
    return img.output()

def coverage(doc,w):
    d=doc['ranking']; small=w<480
    h=254 if small else 238
    img=Image(w,h,'Twelve candidates, six places, four shared selections and two unique to each list.')
    left=4 if small else 194; right=w-(5 if small else 157)
    for i,(key,lab) in enumerate([('eligible','Eligible trades'),('capacity','Each shortlist'),('common','In both lists'),('unique','Unique per list')]):
        v=(d[key] if key!='unique' else d['capacity']-d['common']); n=d['eligible']
        yy=36+i*62 if small else 28+i*59
        col=WHITE if i<2 else COPPER
        img.box(left,yy-7,right-left,14,GRID)
        img.box(left,yy-7,(right-left)*v/n,14,col)
        img.label(4,yy-16 if small else yy+6,lab,14 if small else 18,WHITE,weight=500)
        val=f'{v}  ·  {v/n:.1%}'
        img.label(w-4,yy-16 if small else yy+6,val,13 if small else 16,col,'end',MONO)
    return img.output()

def export(doc,out):
    out.mkdir(exist_ok=True,parents=True)
    for key,fn in zip(NAMES,[path_chart,ranking,breadth,exits]):
        for mode in ('primary','alternate'):
            for form,w in [('wide',930),('medium',560),('phone',296),('mini',224)]:
                if mode=='alternate' and form=='mini':continue
                (out/f'{key}-{mode}-{form}.svg').write_text(fn(doc,w,mode,form))
    for code,fn in [('entry',waterfall),('ranking',coverage)]:
        for form,w in [('wide',850),('phone',296)]:
            (out/f'{code}-accounting-{form}.svg').write_text(fn(doc,w))
    for k,w in [('cover',600),('smallcover',308)]:
        (out/(k+'.svg')).write_text(path_chart(doc,w,'primary',k))
    for tag,item,digits in [('entry',doc['entry'],0),('ranking',doc['ranking'],2)]:
        for name,w in [('phone',296),('wide',610)]:
            p=item['all']['difference'] if tag=='entry' else item['model']['per_1000']
            (out/f'{tag}-range-{name}.svg').write_text(interval_svg(p,*item['interval'],w,digits,tag))

if __name__=='__main__':
    export(read(),HERE/'figures')
