"""Test the solid return forced by a one-sided separating latitude on two developed disks."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution, minimize
import evaluate as old

def lower_support(e, ell, static_width):
    horizontal=np.linalg.norm(e[:2])
    return ell*horizontal+max(0.,-static_width*e[1])+old.G*(1+e[2])

def support_cost(w,e,opposing,H):
    h,y,z,a,gamma=w
    c,s=np.cos(gamma),np.sin(gamma)
    # d is an actual feasible offset; use projections alone to exclude both marks from the contraction ball.
    bound=min(1., (1.+2*c-a)/(1.+c))
    best=h+1.-s
    if bound>0:
        for d in (bound*.25,bound*.5,bound*.75,bound-1.e-8):
            if d<=0:continue
            hole=max(0.,a-(2.-d)*c)
            plane=h-d*s
            if min(plane-(H-d)*e[2],plane-(-2*old.G-old.E+d)*e[2])<=hole:continue
            best=max(best,h+1.+s+2*d)
    return best+opposing

def trial(src,k,archive,number,out):
    with np.load(src) as data:X,N,l,H,ap=old.realdisk(data,k)
    rows=[]
    for f in Path(archive).rglob('one-sided-positive-rim-windows.json'):
        obj=json.loads(f.read_text())
        if obj['cut']==k:
            rows.extend(obj['all_circles'])
    assert len(rows)==55, len(rows)
    scan=sorted(rows,key=lambda v:(v['az'],v['el']))
    cL=(.56,.42)[k];ell=ap+.004
    pc=np.r_[X[::max(1,len(X)//12),::12].reshape(-1,3),X[-1,::6]]
    nc=np.r_[N[::max(1,len(X)//12),::12].reshape(-1,3),N[-1,::6]]
    pp=np.r_[X[::5,::2].reshape(-1,3),X[-1]]
    nn=np.r_[N[::5,::2].reshape(-1,3),N[-1]]
    circle_angles=lambda n:np.stack((np.cos(np.arange(n)*2*np.pi/n),np.sin(np.arange(n)*2*np.pi/n)),axis=1)
    light,dense=circle_angles(40),circle_angles(384)
    result=[]
    for j,row in enumerate(scan):
        if j%4!=number:continue
        az,el,req=row['az'],row['el'],row['req']
        e,f,g=old.basis(az,el)
        work=old.prepare(pc,nc,e,f,g)
        held=old.prepare(pp,nn,e,f,g)
        opp=max(1.-float(np.min((pp-nn)@e)),lower_support(e,ell,cL))
        def gates(w,proper,table,angles):
            gap,D,center=old.circle(w,e,f,g,table,ell,cL,angles)
            sc=support_cost(w,e,opp,H)
            if proper:
                return dict(az=az,el=el,required=hreq,old_requirement=req,w=w.tolist(),center=center.tolist(),
                            gap=gap,D=D,return_D=sc,opposing=opp,
                            score=min(gap,10-D,10-sc,w[0]-hreq,w[3]**2-(1+np.sin(w[4])**2)))
            return min(gap,9.995-D,9.995-sc,w[0]-hreq,w[3]**2-(1+np.sin(w[4])**2))
        # hreq is a reused finite path price. The two already-certified planes are included as a separate check.
        hreq=req+.012
        box=[(hreq-.04,max(7.15,hreq+.04)),(-3.5,3.5),(-1.8,6.8),(1.05,2.90),(-1.52,1.52)]
        def score(w):return -gates(w,False,work,light)
        opt=differential_evolution(score,box,seed=1001+97*k+j,popsize=7,maxiter=52,tol=.001,polish=False)
        local=minimize(score,opt.x,method='Nelder-Mead',bounds=box,options={'maxiter':180,'xatol':2e-6,'fatol':1e-6})
        w=local.x if local.fun<opt.fun else opt.x
        r=gates(w,True,held,dense);r['work']=-min(local.fun,opt.fun)
        result.append(r)
        if az==90 and el==(22,32)[k]:
            hreq=(5.59,5.486)[k]
            zz=w.copy();zz[0]=max(zz[0],hreq+.002)
            result.append(dict(**gates(zz,True,held,dense),old_continuous_plane=True))
    result.sort(key=lambda a:-a['score'])
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/'topological-return-prices.json').write_text(json.dumps(result))
    print('RETURN_THROUGH_THE_HARD_COMPONENTS',k,number,json.dumps(result[:3]),flush=True)
if __name__=='__main__':trial(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),sys.argv[5])
