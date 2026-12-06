"""Use only the two true upper axial pairs, and genuine selectable marks on an elliptical opening."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb
import certificate as old
num=old.num
off=np.arange(33)/32*np.pi/2
TH=(0,12,22.5,35,45,55,65,75,82,90)
HEIGHT=(.35,.55,.70,.85,1.,1.15,1.30,1.45)
def shape(ax,ay,R):
    if ax*ax<R*ay:
        return np.sqrt(max(0.,(ay*ay-ax*ax)*(ax*ax-R*R)))/ax
    return ay-R
def raywindow(d,ax,ay,z,cs,sn):
    t=z-d;R=np.sqrt(4*d*d-t*t)
    if R>=ax:return None
    width=min(np.hypot(ax*sn,ay*cs)-R,abs(sn)*(ax-R)+abs(cs)*shape(ax,ay,R))
    if width>=d:return None
    lo=np.sqrt(d*d-width*width);hi=1./np.hypot(cs/ax,sn/ay)-np.sqrt(d*d-t*t)
    if hi<lo:return None
    return lo,hi
def choose(ax,ay,d,y,zw,x,zs):
    candidates=[]
    Q=np.c_[ax*np.cos(off),ay*np.sin(off)]
    for order in (0,1):
        initial=np.array([0.,y]) if order==0 else np.array([y,0.])
        final=np.array([0.,x]) if order==0 else np.array([x,0.])
        target=np.hypot(np.linalg.norm(final-Q,axis=1),zs)
        for deg in TH:
            th=deg*np.pi/180;v=np.array([np.cos(th),np.sin(th)])
            for mult in HEIGHT:
                z=mult*d;b=raywindow(d,ax,ay,z,*v)
                if b is None:continue
                rho=np.linspace(*b,13);Y=rho[:,None]*v
                P=np.hypot(np.linalg.norm(Y-initial,axis=1),zw-z)
                D=np.hypot(np.linalg.norm(Y[:,None]-Q,axis=2),z)
                p=np.maximum(P[:-1],P[1:]);q=np.maximum(D[:-1],D[1:])
                U=2*d*(np.arcsin(np.minimum(1.,p[:,None]/(2*d)))+np.arcsin(np.minimum(1.,q/(2*d))))
                score=(target**2-U**2)/(target**2+U**2)
                score[(p[:,None]>=2*d)|(q>=2*d)]=-1.
                ix=np.argmax(score,axis=1);price=np.min(score[np.arange(len(ix)),ix])
                if price>0:
                    candidates.append((float(price),order,deg,mult,ix.tolist()))
    candidates.sort(reverse=True);return candidates
def verify(ax,ay,d,y,zw,x,zs,prop):
    _,order,deg,mult,witness=prop
    z=d*num(mult);t=z-d;R=(4*d*d-t*t).sqrt()
    th=arb.pi()*num(deg)/180;cs=th.cos();sn=th.sin()
    yc=ay-R
    if ax*ax<R*ay:
        yc=((ay*ay-ax*ax)*(ax*ax-R*R)).sqrt()/ax
    width=old.norm(ax*sn,ay*cs)-R
    width=width.min(abs(sn)*(ax-R)+abs(cs)*yc)
    if not width<d:return None
    lo=(d*d-width*width).sqrt();hi=1/old.norm(cs/ax,sn/ay)-(d*d-t*t).sqrt()
    if not lo<hi:return None
    rows=[]
    for j,idx in enumerate(witness):
        base=lo+(hi-lo)*j/len(witness);end=lo+(hi-lo)*(j+1)/len(witness)
        rho=base.union(end)
        ang=arb.pi()*idx/64
        qx=ax*ang.cos();qy=ay*ang.sin()
        k0,k1=(arb(0),y) if not order else (y,arb(0))
        b0,b1=(arb(0),x) if not order else (x,arb(0))
        p=old.norm(rho*cs-k0,rho*sn-k1,z-zw)
        q=old.norm(rho*cs-qx,rho*sn-qy,z)
        if not p<2*d or not q<2*d:return None
        U=2*d*((p/(2*d)).asin()+(q/(2*d)).asin())
        target=old.norm(qx-b0,qy-b1,zs)
        eps=(target*target-U*U)/(target*target+U*U)
        if not eps>num('.000001'):return None
        rows.append(dict(index=idx,rho=[old.bounds(base)[0],old.bounds(end)[1]],
                         upper=old.bounds(U)[1],terminal=old.bounds(target)[0],eps=old.bounds(eps)[0]))
    return dict(order=order,ray=float(deg),height=float(mult),d=old.bounds(d),rows=rows,
                lower=min(r['eps'] for r in rows))
def run(directory,k,source,angles,out):
    roots=[2.5151701053012676,2.5198036025709607];hp=[4.615744093951264,4.6029509614521595]
    raw=json.loads(next(Path(source).rglob(f'case-{k}.json')).read_text())
    strong=raw['initial_high_xyz'];weak=raw['initial_low_xyz']
    with np.load(next(Path(angles).rglob('source.npz'))) as f:
        ii=np.flatnonzero(f['polar_index']==0)[0];j=int(f['cut_count'][k])-1;v=f['scaled_local_xyz_n'][ii,j]
        err=int(f['scaled_radius_errors'][ii,j,1]);P=int(f['price_radius'][j]);A=arb.pi()/(4*int(f['angular_quadrant_count']))
    en=arb(err)/10000000+num('2.415662')*P/10000000*A
    nx=-(A.cos()*int(v[3])-A.sin()*int(v[4]))/10000000+(-en).union(en)
    nz=arb(int(v[5]))/10000000+(-en).union(en)
    cond=[]
    with np.load(next(Path(directory).rglob('elliptical-geometry-candidates.npz'))) as f:rows=f['rows']
    for row in rows:
        l,h,a,b,c=map(num,row[:5]);scale=l/num(roots[k])
        y=scale*old.hull(weak[1]);x=scale*old.hull(strong[0])
        zw=h+scale*(old.hull(weak[2])-num(hp[k]));zs=h+scale*(old.hull(strong[2])-num(hp[k]))
        R=old.radius(x,zs,nx,nz,a+num('.004'),num('2.005').union(num('2.0056')))
        d=num((int(1000*old.bounds(R)[0])-1)/1000)
        assert d<R
        tofloat=lambda w:float(w.mid())
        possible=choose(*map(tofloat,[a,b,d,y,zw,x,zs]))
        ans=None
        for prop in possible:
            ans=verify(a,b,d,y,zw,x,zs,prop)
            if ans is not None:break
        cond.append(dict(row=row.tolist(),receipt=ans,initial_hard_margin=float(row[5])))
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    (out/'ordered-elliptic-hard-material-certificates.json').write_text(json.dumps(cond,separators=(',',':')))
    ok=[r for r in cond if r['receipt']]
    failed=[r for r in cond if not r['receipt']]
    print('CERTIFIED_ELLIPTIC_HARD_FAMILIES',k,len(cond),len(ok),len(failed),
          min((r['receipt']['lower'] for r in ok),default=None),
          sum(r['receipt']['order']==1 for r in ok),
          json.dumps([r['row'] for r in failed],separators=(',',':')),flush=True)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5])
