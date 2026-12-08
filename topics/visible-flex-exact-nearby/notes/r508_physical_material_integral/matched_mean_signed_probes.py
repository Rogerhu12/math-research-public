"""Signed compact H1 Gram probes around the two smallest material-mean wedges."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import sys

import numpy as np

from matched_compact_condensation import cells, load_zip
from matched_mean_preconditioner import ANCHOR, forms


def bank_rows(folder, runs):
    rows=np.zeros((len(runs),7,4,4))
    last=None
    for i,(name,offset,*_) in enumerate(runs):
        if name!=last:
            data={off:(a,b,co) for off,a,b,eps,co in cells(load_zip(folder/name))}
            last=name
        a,b,co=data[offset]
        for k,z in enumerate(co):
            n=min(7,len(z))
            rows[i,:n,k//4,k%4]=z[:n]
    return rows


def trial_mesh(rows):
    indices=[]
    starts=[]
    for i,(a,b,l,r,n,*_) in enumerate(rows):
        n=int(n)
        starts.extend(l+np.arange(n)*((r-l)/n))
        indices.extend([i]*n)
    starts=np.array([*starts,rows[-1,3]])
    which=np.array(indices)
    if len(starts)!=218468:raise ValueError('initial panel count')
    cut=int(np.searchsorted(starts,ANCHOR))
    if starts[cut]!=ANCHOR:
        if min(starts[cut]-ANCHOR,ANCHOR-starts[cut-1])<1e-13:
            cut=int(np.argmin(abs(starts-ANCHOR)))
            starts[cut]=ANCHOR
        else:
            starts=np.insert(starts,cut,ANCHOR)
            which=np.insert(which,cut,which[cut-1])
    h=np.diff(starts)
    print('shared interior meridian',cut,'panel count',len(h),flush=True)
    if np.any(h<=0):raise ValueError('panel widths')
    if np.any(starts[:-1]<rows[which,0]) or np.any(starts[1:]>rows[which,1]):
        raise ValueError('a trial panel crosses a reference polynomial seam')
    return starts,h,which,cut


def design(j,h,x,dx,co,cut):
    mass,stiff=forms()
    ks=3*j
    n=len(h); coeff=np.empty((n,3,2)); moves=np.empty((n,4))
    for start in range(0,n,4096):
        sl=slice(start,min(n,start+4096))
        hh=h[sl];u=x[sl];v=dx[sl]
        def jet(channel):
            a,b,c,d=(-co[sl,channel,k] for k in range(4))
            return np.column_stack((a+u*(b+u*(c+u*d)),v*(b+u*(2*c+3*u*d)),
                                    v*v*(c+3*u*d),v**3*d))
        matrix=np.einsum('ti,ijk->tjk',jet(0),stiff)
        matrix+=hh[:,None,None]**2*np.einsum('ti,ijk->tjk',jet(3)+ks**2*jet(2),mass)
        lift=-np.linalg.solve(matrix[:,2:,2:],matrix[:,2:,:2])
        coeff[sl]=lift
        edge=matrix[:,:2,:2]+matrix[:,:2,2:]@lift
        a=edge[:,0,0];b=edge[:,0,1];d=edge[:,1,1]
        off=a/4-d; hk=hh*math.hypot(1,ks)
        if np.max(off)>=0:raise ValueError('mean transfer pivot')
        moves[sl]=np.column_stack((-(a/4+d-b)/off,-hk/off,
                                  (b*b-a*d)/(hk*off),-(a/4+d+b)/off))
    def ray(first,last,step):
        vec=np.empty(abs(last-first)+1); logs=np.empty_like(vec)
        u,v=1.,0.; log=0.
        vec[0]=1.;logs[0]=0.
        for i,p in enumerate(range(first,last,step),start=1):
            a,b,c,d=moves[p]
            if step<0:a,b,c,d=d,-b,-c,a
            u,v=a*u+b*v,c*u+d*v
            length=math.hypot(u,v);u/=length;v/=length;log+=math.log(length)
            vec[i]=u;logs[i]=log
        return vec*np.exp(logs-logs[-1])
    left=ray(0,cut,1);right=ray(n-1,cut-1,-1)
    y=np.r_[left*right[-1],(right*left[-1])[-2::-1]]
    y[0]=y[-1]=0.
    mid=(y[1:]+y[:-1])*.5;jump=np.diff(y)
    bubbles=coeff[:,:,0]*mid[:,None]+coeff[:,:,1]*jump[:,None]
    trial=np.column_stack((y[:-1],y[1:],bubbles))
    if not np.isfinite(trial).all():raise ValueError('nonfinite trial')
    return trial


def quadrature():
    # Positive interpolatory rule, exact on polynomials of degree <=11.
    t=[F(round((1-math.cos(math.pi*i/11))*2**15),2**16) for i in range(12)]
    weights=[]
    for i,a in enumerate(t):
        p=[F(1)]
        for j,b in enumerate(t):
            if j!=i:
                p=[(v-b*u)/(a-b) for u,v in zip(p+[0],[0]+p)]
        weights.append(sum(z/(i+1) for i,z in enumerate(p)))
    if min(weights)<=0 or any(sum(w*s**i for s,w in zip(t,weights))!=F(1,i+1)
                              for i in range(12)):
        raise ValueError('inexact quadrature')
    return tuple(zip(t,weights))


def interval_gram(modes,trial,h,x,dx,co):
    n=len(modes); k=3*np.asarray(modes)
    size=np.square(k)+1
    norm=np.zeros(n);norm_abs=np.zeros(n)
    gram=np.zeros((n,n));bound=gram.copy()
    for l in range(0,len(h),2048):
        sl=slice(l,min(l+2048,len(h)))
        tr=trial[:,sl,:]; at=np.abs(tr); hh=h[sl]; cs=co[sl]
        mass=np.sum(abs(cs),axis=-1)*(1+1e-11)+1e-290
        for s,weight in RULE:
            bs=np.array([1-s,s,s*s-s,2*s**3-3*s*s+s,5*s**4-10*s**3+6*s*s-s],float)
            ds=np.array([-1,1,2*s-1,6*s*s-6*s+1,20*s**3-30*s*s+12*s-1],float)
            y=tr@bs
            # Compute the affine derivative from its signed endpoint increment.
            # The two endpoint values are exact dyadic trial data; subtracting
            # them has relative error at most one rounding, including Sterbenz.
            jump=tr[:,:,1]-tr[:,:,0]
            p=(jump+tr[:,:,2:]@ds[2:])/hh
            ya=at@np.abs(bs)
            pa=(np.abs(jump)*(1+1e-15)+1e-290+at[:,:,2:]@np.abs(ds[2:]))/hh
            t=x[sl]+float(s)*dx[sl]; w=float(weight)*hh
            vals=((cs[:,:,:,3]*t[:,None,None]+cs[:,:,:,2])*t[:,None,None]+cs[:,:,:,1])*t[:,None,None]+cs[:,:,:,0]
            for i in range(n):
                norm[i]+=np.dot(w,p[i]**2+size[i]*y[i]**2)
                norm_abs[i]+=np.dot(w,pa[i]**2+size[i]*ya[i]**2)
                for j in range(i+1):
                    diff=modes[i]-modes[j]; sign=int(diff>0)
                    D,S,G,V=vals[:,diff,:].T;ad,as_,ag,av=mass[:,diff,:].T
                    term=-D*p[j]*p[i]-(k[i]*k[j]*G+V)*y[i]*y[j]
                    term+=sign*S*(k[i]*p[j]*y[i]-k[j]*p[i]*y[j])
                    freq=ad*pa[j]*pa[i]+(k[i]*k[j]*ag+av)*ya[i]*ya[j]
                    freq+=sign*as_*(k[i]*pa[j]*ya[i]+k[j]*pa[i]*ya[j])
                    gram[i,j]+=np.dot(w,term)
                    bound[i,j]+=np.dot(w,freq)
    ne=1e-9*norm_abs+1e-200
    if np.any(norm<=ne):raise ValueError('degenerate trial')
    radii=np.zeros_like(gram)
    for i in range(n):
        for j in range(i+1):
            scale=math.sqrt(norm[i]*norm[j])
            low=math.sqrt((norm[i]-ne[i])*(norm[j]-ne[j]))
            val=gram[i,j]/scale
            radii[i,j]=radii[j,i]=(1.000001*(1e-9*bound[i,j]/low+
                       abs(val)*(scale/low-1)+1e-14))
            gram[i,j]=gram[j,i]=val
    return gram,radii,norm


def spectrum(g,err):
    eig,U=np.linalg.eigh(g)
    defect=np.linalg.norm(g@U-U*eig)+1e-12*(1+np.linalg.norm(g))
    orth=np.linalg.norm(U.T@U-np.eye(len(g)))+1e-12
    if orth>.001:raise ValueError('eigenframe')
    # Polar part of U, and its distance from U, bound the ordered eigenvalue errors.
    base=(defect+(np.linalg.norm(g)+np.max(abs(eig)))*orth)/(1-orth)
    arithmetic=float(base+np.max(np.sum(err,axis=1))+1e-13)
    radius=arithmetic+6.646997e-6
    gap=float(np.min(abs(eig))-radius-1e-13)
    return dict(eig=eig.tolist(),arithmetic=arithmetic,operator_radius=radius,gap=gap)


def main():
    bank,plan,mean,out=map(Path,sys.argv[1:5])
    prior=Path(sys.argv[5]) if len(sys.argv)==6 else None
    runs=json.loads(plan.read_text());rows=np.load(mean)['runs']
    coeff=bank_rows(bank,runs)
    if not np.array_equal(rows[:,5:],coeff[:,0].reshape(len(rows),16)):
        raise ValueError('signed mean provenance')
    nodes,h,ii,cut=trial_mesh(rows)
    widths=rows[ii,1]-rows[ii,0]
    if np.any(widths<=0):raise ValueError('nonpositive mother width')
    # Exact node containment was verified above. Compute both endpoints
    # independently using differences of nearby positive dyadic clocks.
    def coordinate(t):
        a=rows[ii,0];b=rows[ii,1]
        return np.clip(((t-a)-(b-t))/widths,-1.,1.)
    x=coordinate(nodes[:-1]);last=coordinate(nodes[1:]);dx=last-x
    print('mother-coordinate range',float(x.min()),float(last.max()),flush=True)
    co=coeff[ii]; sums={}
    for center in (3359,13441):
        modes=list(range(center-3,center+4))
        if prior is None:
            trial=np.stack([design(j,h,x,dx,co[:,0],cut) for j in modes])
        else:
            source=prior/f'trial-{center}.npz'
            certified={3359:'8d2e10c7dc01db41606492ae87cd57094730f5473b5bb7302e784c4030795bde',
                      13441:'242fa5157a33d3b1223d99dfe607696b8fddba87e66fe42ed5f39f028edf8369'}
            if hashlib.sha256(source.read_bytes()).hexdigest()!=certified[center]:
                raise ValueError('wrong incoming trial')
            with np.load(source) as data:
                if not np.array_equal(nodes,data['nodes']) or not np.array_equal(modes,data['modes']):
                    raise ValueError('trial mesh/orders disagree')
                trial=data['coefficients']
        G,err,norm=interval_gram(modes,trial,h,x,dx,co)
        blocks={}
        for first,last in ((0,7),(0,6),(1,7),(0,4),(1,5),(2,6),(3,7),(2,4),(3,5),(3,4)):
            s=slice(first,last)
            blocks[str((modes[first],modes[last-1]))]=spectrum(G[s,s],err[s,s])
        dest=out/f'trial-{center}.npz'
        # Shared nodes are binary64 data. Barycentric endpoint values are shared exactly.
        if prior is None:
            np.savez_compressed(dest,nodes=nodes,coefficients=trial,modes=modes)
        else:
            dest=source
        sums[center]=dict(modes=modes,gram=G.tolist(),radii=err.tolist(),norm_squared=norm.tolist(),
                          spectrum=blocks,trial_sha256=hashlib.sha256(dest.read_bytes()).hexdigest())
        print(center,[(key,z['gap']) for key,z in blocks.items()],flush=True)
    (out/'signed-grams.json').write_text(json.dumps(sums,separators=(',',':'))+'\n')


if __name__=='__main__':
    RULE=quadrature()
    main()
