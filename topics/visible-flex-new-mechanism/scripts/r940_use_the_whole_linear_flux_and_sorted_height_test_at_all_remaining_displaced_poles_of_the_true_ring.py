"""Bound the order test over directions on the sphere for surviving finite poles."""
import numpy as np,json,sys,hashlib
from pathlib import Path
import itertools
from r940_count_first_jet_sheets_at_distance_extrema_and_pay_the_same_normal_on_both_nonmirror_seats import Circle,dot

def boxes(N,D,sign,h,b,limit,depth):
    # sign[k] multiplies the indicator D[k]-N[k]@e>0.  Other rows require b-h@e>=0.
    E=N/D[:,None]
    H=E[sign>0].sum(axis=0)-E[sign<0].sum(axis=0)
    mat=np.vstack([E,H[None,:],h])
    rhs=np.r_[np.ones(len(D)),0.,b]
    flux_reject=0;ranks_reject=0;extra=0
    m1=sign>0;m2=~m1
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
        feasible=np.all(R[:,m+1:]+dw[:,m+1:]>=0,axis=1)
        # A positive term is included if possible. A negative term counts only if forced.
        best=((R[:,:m]+dw[:,:m]>0)@(sign>0).astype(int)
             -(R[:,:m]-dw[:,:m]>0)@(sign<0).astype(int))
        keep=np.flatnonzero(feasible&(best>=2))
        if not len(keep):continue
        extra+=len(keep)
        trial=keep[(R[keep,m]+dw[keep,m])>0]
        flux_reject+=len(keep)-len(trial)
        if not len(trial):continue
        lower=np.sort((a[trial,:m]-dw[trial,:m])[:,m1],axis=1)
        upper=np.sort((a[trial,:m]+dw[trial,:m])[:,m2],axis=1)
        keep=trial[np.all(lower<=upper,axis=1)]
        ranks_reject+=len(trial)-len(keep)
        if not len(keep):continue
        exact=(R[keep,:m]>0)@sign
        ok=(exact>=2)&(np.min(R[keep,m:],axis=1)>2e-9)&(np.min(abs(R[keep,:m]),axis=1)>1e-9)
        ok&=np.min(np.sort(a[keep,:m][:,m2],axis=1)-np.sort(a[keep,:m][:,m1],axis=1),axis=1)>1.e-8
        if np.any(ok):
            ii=keep[np.flatnonzero(ok)[0]]
            return dict(status='direction',e=E[ii].tolist(),tries=tried,max_level=max_level,extra=extra,flux=flux_reject,ranks=ranks_reject)
        for i in keep:
            if K[i]>=depth:rem+=1;continue
            half=L[i]*.5
            for x,y in [(-1,-1),(-1,1),(1,-1),(1,1)]:
                stack.append((Y[i]+half*(x*A[i]+y*B[i]),A[i],B[i],half,K[i]+1))
    return dict(status='unresolved' if stack or rem else 'excluded',tries=tried,max_level=max_level,remaining=rem+len(stack),extra=extra,flux=flux_reject,ranks=ranks_reject)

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
    z=np.load(cfg["sources"][0]["input"],allow_pickle=False)
    data=json.loads(Path(cfg["sources"][1]["input"]).read_text())
    L=Circle(z,1,cfg)
    rows=[]
    for item in data:
        if item["status"]=="excluded":continue
        P=np.array(item["P"]);row=run(L,z,P,cfg)
        row["old"]=item["status"]
        if "e" in item:
            e=np.array(item["e"]);C=L.C;q=L.q
            R=L.X-P;sig=dot(R,L.N);a=dot(R,L.E);B=C*L.V-q*R
            i=np.flatnonzero((a<0)!=(np.roll(a,-1)<0));j=(i+1)%L.n
            rate=a[j]-a[i];t=-a[i]/rate
            h=((B[i]+(B[j]-B[i])*t[:,None])@e)/(sig[i]+(sig[j]-sig[i])*t)
            diff=np.sort(h[rate<0])-np.sort(h[rate>0])
            row["old_flux"]=float(diff.sum())
            row["old_margin"]=float(diff.min())
            row["old_energy"]=item.get("energy")
        print("CRITICAL_SUPPORT",json.dumps(row),flush=True)
        rows.append(row)
    file=dest/"critical-supports-with-free-pole.json"
    file.write_text(json.dumps(rows))
    print("RANK_SHA",hashlib.sha256(file.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
