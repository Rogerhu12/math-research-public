"""Price all native breaks and all literal correction spans on the shaped eight-packet input."""
import argparse,json,importlib.util
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
p=importlib.util.spec_from_file_location('E',HERE/'3f95_strong_eight_packet_real_xyz.py');E=importlib.util.module_from_spec(p);p.loader.exec_module(E)
def axes(seed,fields,nx,ny):
    tx=set([0.,.04,.108,.374,.11764,.1181174,.2496])|set(.108+(.374-.108)*np.r_[0.,.04,.46,.54,.96,1.,np.arange(9)/8])
    ty=set(abs(seed.Y_KNOTS))|{0.,.04,.005,.0066932,.02,.02064516129032258}
    for f in fields:
        tx.update(f['tx']);ty.update(abs(f['ty']))
    def fill(knots,n):
        k=np.unique(knots);return np.unique(np.r_[k,(k[:-1,None]+np.diff(k)[:,None]*np.arange(1,n)[None]/n).ravel()])
    return fill(sorted(tx),nx),fill(sorted(ty),ny)
def run(o):
    seed=E.Eight.build();ids=[E.H.sha(f) for f in o.fields];fields=[dict(np.load(f,allow_pickle=False)) for f in o.fields]
    for i,v in enumerate(fields):
        if list(map(str,v['background']))!=ids[:i] or str(v['seed'])!=E.H.sha(HERE/'3f95_strong_eight_curved_envelope.py'):raise ValueError('unrelated target or fields')
        if np.max(abs(v['C']-v['C'][:,::-1]*[1.,-1.,1.]))>1e-18:raise ValueError('unmeasured y asymmetry')
    x,y=axes(seed,fields,o.x,o.y);ph=np.unique(np.r_[np.pi*np.arange(o.times)/o.times,np.pi*(np.arange(o.times)+.413)/o.times,np.pi,.1308996939,np.arctan2(16,63),1.69162681347])
    target=seed.frozen_metric(x,y,12);e,f,g=np.moveaxis(target,-1,0);r=f/e;s=g-r*f
    tab=[]
    for F in fields:
        X,Y=E.H.basis(F['tx'],x),E.H.basis(F['ty'],y)
        c=F['C'];m=int(F['modes'])
        tab.append((m,[np.einsum('xi,yj,ijkc->xykc',X[a],Y[b],c,optimize=True) for a,b in E.FIELDS]))
    result=[dict(peak=0.,K=0.,where=[]) for i in range(len(fields)+1)];hottest=[]
    for t,raw in zip(ph,seed.iter_phases(x,y,ph,12)):
        jets=list(raw)
        for k in range(len(result)):
            if k:
                m,rows=tab[k-1];h=np.array([1.]+[v for n in range(1,m+1) for v in (np.cos(n*t),np.sin(n*t))])
                jets=[a+np.einsum('xykc,k->xyc',b,h) for a,b in zip(jets,rows)]
            _,V,U,A,B,C=jets;dot=lambda p,q:np.sum(p*q,axis=-1)
            ee=dot(V,V);ff=dot(V,U);gg=dot(U,U);x0=ee-e;y0=ff-f;z0=gg-g
            d=x0/e;h=(y0-r*x0)/np.sqrt(e*s);b=(z0-2*r*y0+r*r*x0)/s;v=(abs(d+b)+np.hypot(d-b,2*h))/2
            N=np.cross(V,U);den=np.linalg.norm(N,axis=-1);N/=den[...,None]
            ke,kf,kg=[dot(vv,N) for vv in (A,B,C)];H=(ke*gg-2*kf*ff+kg*ee)/(2*den**2);K=abs(H)+np.sqrt(np.maximum(0,H*H-(ke*kg-kf*kf)/den**2))
            i,j=np.unravel_index(np.argmax(v),v.shape);hit=[float(v[i,j]),float(x[i]),float(y[j]),float(t)]
            result[k]['K']=max(result[k]['K'],float(np.max(K)))
            if v[i,j]>result[k]['peak']:result[k].update(peak=hit[0],where=hit[1:])
            if k==len(result)-1:hottest.append(hit)
    r=dict(hashes=ids,grid=[len(x),len(y),len(ph)],material_reflections='native and literal projections x/y',fields=result,hot=sorted(hottest,reverse=True)[:12])
    print(json.dumps(r),flush=True)
if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('fields',type=Path,nargs='+');q.add_argument('--x',type=int,default=4);q.add_argument('--y',type=int,default=3);q.add_argument('--times',type=int,default=30);run(q.parse_args())
