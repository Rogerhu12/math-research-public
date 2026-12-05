"""Proper coarse B-spline physical combinations in the exact saved fine shoulder controls."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

def hierarchy(g,radial=10,modes=5):
    fine=g.sp.t;u,counts=np.unique(fine,return_counts=True)
    mid=u[1:-1];inter=np.unique([mid[np.argmin(abs(mid-v))] for v in np.linspace(0.,1.,radial+1)[1:-1]])
    parts=np.r_[[u[0]]*4,inter,[u[-1]]*4]
    nb=len(parts)-4;coarse=BSpline(parts,np.eye(nb)[:,3:-3],3)
    for v,n in zip(u,counts):
        difference=n-np.count_nonzero(coarse.t==v)
        if difference>0:coarse=coarse.insert_knot(v,difference)
    if not np.array_equal(coarse.t,fine) or np.any(coarse.c[:3]) or np.any(coarse.c[-3:]):
        raise ArithmeticError('coarse physical basis failed actual knot inclusion')
    small=coarse.c[3:-3]/g.scale[:,None]
    angles=np.eye(g.modes+1)[:,:modes]
    proj=sparse.kron(sparse.csr_matrix(small),sparse.csr_matrix(angles),format='csr')
    return sparse.vstack((proj,sparse.csr_matrix((3,proj.shape[1]))),format='csr')

def length_rows(g,ch,c,order=7):
    from c9e73f4a_shape_integrals import gauss,radial
    u=np.array([0.,np.pi/2]);ends=np.unique(np.r_[0.,1.,g.conformal_breaks,g.sp.t,g.base.ends,
        1-g.endcap.width/g.l,1-g.endcap.width/(4*g.l),1-g.rho/(8*g.l)])
    t,w=gauss(ends,order);length=np.zeros(2);rows=np.zeros((2,g.dim));L=ch.length(c)
    for i in range(0,len(t),12):
        tt=t[i:i+12];wt=w[i:i+12];raw=g.base.at(tt,u);St=g.base.at(tt,u,1,0)
        S=St*radial(g,tt,u,0,0)+raw*radial(g,tt,u,1,0);rate=np.linalg.norm(S,axis=0)
        a=(S*St).sum(0)/rate;b=(S*raw).sum(0)/rate
        B=g.design(tt,u,0,0);T=g.design(tt,u,1,0)
        rows+=np.einsum('t,tu,tuj->uj',wt,a,B)+np.einsum('t,tu,tuj->uj',wt,b,T)
        length+=wt@rate
    return (length/L)**2-1,2*(length/L**2)[:,None]*rows

if __name__=='__main__':
    from pathlib import Path
    import json
    from c9e73f4a_transport_parent import reopen
    from c9e73f4a_transport_solve import STATE
    from c9e73f4a_conformal_exchange import forms
    base=Path('..');g,ch,c,*_=reopen(base/'step3.json',base/'shape4.json',base/'collar-output/collar.json',Path('refined-final.json'),STATE,Path('mixed-guide.json'),base/'guide.json')
    M=hierarchy(g);r,J=length_rows(g,ch,c);coarse=J@M
    t=np.unique(np.r_[np.linspace(0,1,79),np.arange(g.j+1)/g.j,g.conformal_breaks,
        np.linspace(0,.24,35),1-g.endcap.width/g.l,1-g.endcap.width/(4*g.l)])
    u=np.linspace(0,np.pi/2,49)[::4];sf=np.zeros(g.dim);sc=np.zeros(M.shape[1])
    for i in range(0,len(t),3):
        _,_,_,_,B=forms(g,t[i:i+3],u);B=B.reshape(-1,g.dim);sf=np.maximum(sf,abs(B).max(0));sc=np.maximum(sc,abs(B@M).max(0))
    fine=np.minimum(np.r_[np.full(g.ordinary,.0025),np.ones(3)],.9/(2.56921*np.maximum(1e-12,sf)))
    wide=np.minimum(.0025,.9/(2.56921*np.maximum(1e-12,sc)))
    # Width guaranteed to fit the old inherited trust rectangle if this single coarse coefficient moves.
    maxratio=abs(M).multiply((1/fine)[:,None]).max(axis=0).toarray()[0]
    inherited=1/np.maximum(maxratio,1e-10)
    print(json.dumps(dict(residuals=r.tolist(),fine_independent_sum_budget=(abs(J)@fine).tolist(),coarse_change_sum_budget=(abs(coarse)@wide).tolist(),
        ncoarse=M.shape[1],gain_quantiles=np.quantile(wide/inherited,[0,.1,.25,.5,.75,.9,1]).tolist(),native_median=np.median(fine),coarse_median=np.median(wide),
        physical_gradient_coarse=np.max(abs(coarse),axis=1).tolist())))
