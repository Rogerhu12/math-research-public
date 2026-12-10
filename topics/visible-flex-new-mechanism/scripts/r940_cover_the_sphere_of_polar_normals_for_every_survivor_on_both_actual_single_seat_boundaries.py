"""Bound the order test over directions on the sphere for surviving finite poles."""
import numpy as np,json,sys,hashlib
from pathlib import Path
import itertools
from r940_count_first_jet_sheets_at_distance_extrema_and_pay_the_same_normal_on_both_nonmirror_seats import Circle,dot

def boxes(N,D,sign,h,b,limit,depth):
    # sign[k] multiplies the indicator D[k]-N[k]@e>0.  Other rows require b-h@e>=0.
    mat=np.vstack([N,h]);rhs=np.r_[D,b]
    mag=np.linalg.norm(mat,axis=1)
    m=len(D);tried=0;max_level=0;rem=0
    seeds=np.eye(3)[[0,1,2,0,1,2]]*np.repeat([1.,-1.],3)[:,None]
    p=np.roll(seeds,1,axis=1);q=np.roll(seeds,2,axis=1)
    stack=[(s,u,v,1.,0) for s,u,v in zip(seeds,p,q)]
    while stack and tried<limit:
        block=stack[-256:];del stack[-256:]
        Y,A,B,L,K=[np.asarray(v) for v in zip(*block)]
        tried+=len(Y);max_level=max(max_level,int(K.max()))
        d=np.linalg.norm(Y,axis=1);E=Y/d[:,None]
        a=E@mat.T
        # Exact enclosure by |e-e0| <= sqrt(2)*half-width, using the 1-Lipschitz
        # normalization on each face.  Separate the tangent and quadratic parts.
        rad=np.sqrt(2.)*L[:,None]
        rad=np.minimum(rad,2*rad/(d[:,None]+np.maximum(1.,d[:,None]-rad)))
        dw=rad*np.sqrt(np.maximum(0.,mag**2-a**2))+.5*rad*rad*abs(a)+2e-11
        R=rhs-a
        feasible=np.all(R[:,m:]+dw[:,m:]>=0,axis=1)
        # A positive term is included if possible. A negative term counts only if forced.
        best=((R[:,:m]+dw[:,:m]>0)@(sign>0).astype(int)
             -(R[:,:m]-dw[:,:m]>0)@(sign<0).astype(int))
        keep=np.flatnonzero(feasible&(best>=2))
        if not len(keep):continue
        exact=(R[keep,:m]>0)@sign
        ok=(exact>=2)&(np.min(R[keep,m:],axis=1)>2e-9)&(np.min(abs(R[keep,:m]),axis=1)>1e-9)
        if np.any(ok):
            ii=keep[np.flatnonzero(ok)[0]]
            return dict(status='direction',e=E[ii].tolist(),tries=tried,max_level=max_level)
        for i in keep:
            if K[i]>=depth:rem+=1;continue
            half=L[i]*.5
            for x,y in [(-1,-1),(-1,1),(1,-1),(1,1)]:
                stack.append((Y[i]+half*(x*A[i]+y*B[i]),A[i],B[i],half,K[i]+1))
    return dict(status='unresolved' if stack or rem else 'excluded',tries=tried,max_level=max_level,remaining=rem+len(stack))

def winding(u):
    v=np.roll(u,-1,axis=0)
    return int(np.rint(np.sum(np.arctan2(u[:,0]*v[:,1]-v[:,0]*u[:,1],dot(u,v)))/(2*np.pi)))

def run(L,z,P,cfg):
    C=L.C;q=L.q;r=cfg['r'];diam=cfg['diameter']
    R=L.X-P;a=dot(R,L.E);sig=dot(R,L.N)
    i=np.flatnonzero((a<0)!=(np.roll(a,-1)<0));j=(i+1)%L.n
    rate=a[j]-a[i];t=-a[i]/rate;T=C*L.V-q*R
    D=sig[i]+(sig[j]-sig[i])*t
    B=T[i]+(T[j]-T[i])*t[:,None]
    k=L.near
    y=R[k]-r*L.N[k]
    H=np.vstack([R[k],y,-R[k]])
    rhs=np.r_[np.zeros(len(k)),((diam-2*r)**2-r*r-dot(y,y))/(2*r),dot(R[k],R[k])/(2*r)]
    row=boxes(B,D,np.sign(rate).astype(int),H,rhs,cfg["limit"],cfg["depth"])
    row.update(P=P.tolist(),crossings=len(i))
    if row['status']=='direction':
        e=np.array(row['e']);d=-R@e
        b=(sig-T@e)
        row['wind']=winding(np.c_[-C*a,b]);row['min_d']=float(d.min())
        if d.min()>0 and sig.min()>0:
            v=-C*a/d;u=b/sig
            row['energy']=float(.5*(v@np.roll(u,-1)-u@np.roll(v,-1)))
        W=z['state']
        om=C*(L.V-L.E*W[:,1,None])/W[:,0,None]-q*L.N
        tp=C*L.E-np.cross(om,R)
        u=np.cross(e,np.eye(3)[np.argmin(abs(e))]);u/=np.linalg.norm(u)
        v=np.cross(e,u)
        row['tangent_wind']=winding(np.column_stack([tp@v,-tp@u]))
        row['vertical_wind']=winding(np.column_stack([om@e-1.,tp@e]))
    return row

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    for item in cfg['sources']:
        assert hashlib.sha256(Path(item['input']).read_bytes()).hexdigest()==item['sha']
    for key,src in enumerate(cfg['sources'][:2]):
        z=np.load(src['input'],allow_pickle=False)
        doc=json.loads(Path(cfg['sources'][2+key]['input']).read_text())[-1]
        L=Circle(z,1,cfg)
        rows=[]
        for name in ("trials","misc"):
            for item in doc[name]:
                if item['gate'] not in ('open','many alternations'):continue
                row=run(L,z,np.array(item['P']),cfg)
                row['source']=name
                rows.append(row)
        file=dest/f'actual-normal-boxes-{key}.json'
        file.write_text(json.dumps(rows))
        data=[r for r in rows if r['source']=='trials']
        cap=[r for r in data if 'energy' in r]
        winner=max(cap,key=lambda u:u["energy"],default=None)
        print("SPHERICAL",json.dumps(dict(key=key,counts={k:sum(r['status']==k for r in data) for k in ['open','direction','excluded','unresolved']},
              tests=sum(r['tries'] for r in data),maxlevel=max(r["max_level"] for r in data),
              axis=[r for r in data if r['P'][:2]==[0.,0.]],misc=[r for r in rows if r['source']=='misc'],
              best=winner,sha=hashlib.sha256(file.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':main()
