"""Use the actual line from every possible interior center to a true selected point of the aperture."""
from pathlib import Path
import json,sys
from collections import deque
import numpy as np
from flint import arb
import certificate as old
num=old.num
def midpoint(w):return float(w.mid())
def source(oldfile,cap,sector,k,row):
    L,H,a,b=map(num,row[:4])
    base=json.loads(next(Path(oldfile).rglob(f'case-{k}.json')).read_text());x=base['initial_high_xyz'];y=base['initial_low_xyz']
    scale=L/num([2.5151701053012676,2.5198036025709607][k])
    hh=num([4.615744093951264,4.6029509614521595][k])
    strong=scale*old.hull(x[0]);weak=scale*old.hull(y[1])
    hs=H+scale*(old.hull(x[2])-hh);hw=H+scale*(old.hull(y[2])-hh)
    with np.load(next(Path(sector).rglob('source.npz'))) as f:
        row0=np.flatnonzero(f['polar_index']==0)[0];j=int(f['cut_count'][k])-1;v=f['scaled_local_xyz_n'][row0,j]
        err=int(f['scaled_radius_errors'][row0,j,1]);p=int(f['price_radius'][j]);u=arb.pi()/(4*int(f['angular_quadrant_count']))
    en=arb(err)/10000000+num('2.415662')*p/10000000*u
    nx=-(u.cos()*int(v[3])-u.sin()*int(v[4]))/10000000+(-en).union(en)
    nz=arb(int(v[5]))/10000000+(-en).union(en)
    RR=old.radius(strong,hs,nx,nz,a+num('.004'),num('2.005').union(num('2.0056')))
    d=num((int(1000*old.bounds(RR)[0])-1)/1000)
    return a,b,d,weak,hw,strong,hs
def make(a,b,d,weak,hw,strong,hs,order,mult):
    z=d*num(mult);t=z-d;R=(4*d*d-t*t).sqrt();s=(d*d-t*t).sqrt()
    W=a-R;Y=b-R
    if a*a<R*b:Y=((b*b-a*a)*(a*a-R*R)).sqrt()/a
    ids=range(256)
    vx=[(arb.pi()*i/128).cos() for i in ids];vy=[(arb.pi()*i/128).sin() for i in ids]
    qx=[a*v for v in vx];qy=[b*v for v in vy]
    Q=np.c_[[midpoint(v) for v in qx],[midpoint(v) for v in qy]]
    normal=np.c_[[midpoint(v) for v in vx],[midpoint(v) for v in vy]]
    support=[old.norm(a*x,b*y)-R for x,y in zip(vx,vy)]
    P=[(arb(0),weak),(arb(0),-weak)] if order==0 else [(weak,arb(0)),(-weak,arb(0))]
    end=[(arb(0),strong),(arb(0),-strong)] if order==0 else [(strong,arb(0)),(-strong,arb(0))]
    xf=np.array([[midpoint(v),midpoint(w)] for v,w in P])
    tar=np.array([[midpoint(old.norm(ex-q,ey-y,hs)) for q,y in zip(qx,qy)] for ex,ey in end])
    df=midpoint(d);zf=midpoint(z);sf=midpoint(s);hf=midpoint(hw)
    sx=np.array([midpoint(x) for x in support])
    def cell(ix,iy,den):
        cx=W*(arb(2*ix+1)/(2*den));cy=Y*(arb(2*iy+1)/(2*den))
        dx=W/(2*den);dy=Y/(2*den);rad=old.norm(dx,dy)
        cm=np.array([midpoint(cx),midpoint(cy)]);rr=old.bounds(rad)[1]
        # Exact cell-outside test after selecting a possible separating support line.
        margins=normal@cm-sx
        for j in np.argsort(-margins)[:2]:
            if cx*vx[j]+cy*vy[j]-dx*abs(vx[j])-dy*abs(vy[j])>support[j]:
                return dict(outside=int(j))
        diff=Q-cm;length=np.linalg.norm(diff,axis=1);v=diff/length[:,None]
        Y1=cm+df*v;Y2=Q-sf*v
        p=np.hypot(np.maximum(np.linalg.norm(xf[:,None]-Y1,axis=2),
                             np.linalg.norm(xf[:,None]-Y2,axis=2))+rr,hf-zf)
        q=np.hypot(np.maximum(sf,np.maximum(0.,length-df)+rr),zf)
        U=2*df*(np.arcsin(np.minimum(1.,p/(2*df)))+np.arcsin(np.minimum(1.,q/(2*df))))
        S=(tar*tar-U*U)/(tar*tar+U*U);S[(p>=2*df)|(q[None,:]>=2*df)]=-1.
        for idx in np.argsort(-S.ravel())[:3]:
            i,j=np.unravel_index(idx,S.shape)
            if S[i,j]<=.000001:break
            q0,q1=qx[j],qy[j];u,w=q0-cx,q1-cy
            ll=old.norm(u,w)
            # Along the segment between c and cell center the endpoint maps have Lipschitz norm at most one.
            if not ll-rad>d:continue
            v0,v1=u/ll,w/ll
            endpts=[(cx+d*v0,cy+d*v1),(q0-s*v0,q1-s*v1)]
            px,py=P[i]
            dd=[old.norm(xx-px,yy-py)+rad for xx,yy in endpts]
            dp=old.norm(dd[0].max(dd[1]),hw-z)
            dq=old.norm((ll-d+rad).max(s),z)
            if not dp<2*d or not dq<2*d:continue
            upper=2*d*((dp/(2*d)).asin()+(dq/(2*d)).asin())
            ex,ey=end[i];last=old.norm(ex-q0,ey-q1,hs)
            ep=(last*last-upper*upper)/(last*last+upper*upper)
            if ep>num('.000001'):
                return dict(p=int(i),q=int(j),U=old.bounds(upper)[1],end=old.bounds(last)[0],eps=old.bounds(ep)[0])
        return None
    return cell,old.bounds(W),old.bounds(Y)
def trial(src,order,mult,depth):
    cell,W,Y=make(*src,order,mult);queue=deque([(0,0,1)]);done=[];unresolved=[];visited=0
    while queue:
        x,y,n=queue.popleft();visited+=1
        val=cell(x,y,n)
        if val is not None:done.append([x,y,n,val]);continue
        if n>=2**depth:unresolved.append([x,y,n]);continue
        queue.extend((2*x+i,2*y+j,2*n) for i in (0,1) for j in (0,1))
    area=sum((2**depth//v[2])**2 for v in done+unresolved)
    assert area==4**depth
    return dict(order=order,height=mult,halfwidths=[W,Y],depth=depth,visited=visited,accepted=done,unresolved=unresolved,
                normalized_numerator=area,normalized_denominator=4**depth,
                lower=min((v[3]['eps'] for v in done if 'eps' in v[3]),default=None))
def run(shape,k,base,sector,out):
    pending=[v['row'] for v in json.loads(next(Path(shape).rglob('ordered-elliptic-hard-material-certificates.json')).read_text()) if v['receipt'] is None]
    results=[]
    for p in pending:
        src=source(base,None,sector,k,p)
        progress=[]
        for order,z in [(1,.85),(1,1.),(1,.7),(0,.85),(0,.7),(1,1.15),(0,1.)]:
            r=trial(src,order,z,4);progress.append(r)
            if not r['unresolved']:break
        results.append(dict(row=p,trials=progress))
        print('TRUE_OFFSET_CENTER_COVER',k,p[:5],[(r['order'],r['height'],len(r['accepted']),len(r['unresolved']),r['lower']) for r in progress],flush=True)
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    (out/'full-eroded-center-comparisons.json').write_text(json.dumps(results,separators=(',',':')))
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5])
