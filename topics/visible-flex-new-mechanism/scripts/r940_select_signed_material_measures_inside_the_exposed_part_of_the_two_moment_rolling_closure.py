"""Price genuinely different common signed parallels, including their physical material clocks."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll import bank_material,rotate,mark_rows,Price,normal_bank,ClosedCarrier,load_single


def witnesses(a,b,sg,iterations):
    # Every separation is an exact orthogonal minimization for the current weights.
    n=len(a);w=np.full(n,1/n);bank=[];trace=[];best=-1
    for _ in range(iterations):
        am=w@a;bm=w@b;x=a-am;y=b-bm;U,D,V=np.linalg.svd((x*w[:,None]).T@y)
        T=U@np.diag([1.,1.,sg*np.linalg.det(U@V)])@V
        residual=np.sum((x@T-y)**2,axis=1);value=w@residual
        if value>best:best=value;bw=w.copy()
        bank.append(residual)
        coord=np.array(bank);LP=linprog(np.r_[np.zeros(n),-1.],A_ub=np.c_[-coord,np.ones(len(bank))],
              b_ub=np.zeros(len(bank)),A_eq=[np.r_[np.ones(n),0]],b_eq=[1.],bounds=[(0,None)]*(n+1),method='highs')
        assert LP.success
        trace.append([float(np.sqrt(best)),float(np.sqrt(max(0.,LP.x[-1])))])
        if LP.x[-1]-best<1e-7:break
        w=np.maximum(0.,LP.x[:-1]);w/=w.sum()
    return bw,trace


def footprint(base,cloud,m,theta,bias,scale,R,phi,h,y,S):
    pr=rotate(cloud,phi);order=np.argsort(pr[:,0]);sx,yp=pr[order].T
    s=np.linspace(base.lo+.0002,base.hi-.0002,18001);v,T,k=base.base(s)
    ang=np.unwrap(np.arctan2(T[:,1],T[:,0]));u=scale*s+(R-scale*base.r)*ang+bias
    assert np.diff(u).min()>0
    axes=rotate(m,theta);s0=np.interp(axes[:,0],u,s);y0=axes[:,1]/scale
    ok=(axes[:,0]>u[0]+.001)&(axes[:,0]<u[-1]-.001)
    xx=np.interp(s0,s,v[:,0]);zz=np.interp(s0,s,v[:,1]);qs=np.column_stack((xx,y0,zz))
    sph=S-np.linalg.norm(qs-base.O,axis=1)
    # A pair of cloud points with |s-s0|<=ell spans the full axial interval between their projections.
    # The eroded center curve on this parameter interval has Lipschitz constant <=1.
    gap=np.full(len(m),np.inf)
    for ell in [.008,.018,.035,.065,.12,.2,.35,.55,.82,1.15]:
        if ell>h*.998:continue
        lo=np.searchsorted(sx,s0-ell);hi=np.searchsorted(sx,s0+ell,side='right');dy=np.full(len(m),100.)
        for i in np.flatnonzero(hi>lo):
            ys=yp[lo[i]:hi[i]]
            dy[i]=max(0.,min(ys)-y0[i],y0[i]-max(ys))
        gap=np.minimum(gap,np.hypot(ell/h,dy/y))
    # When h is very small the ellipse boundary is adequate at a single exact material site, too.
    valid=ok&(sph>.007)&(gap<.975)
    normals=np.column_stack((T[:,1],-T[:,0]))
    F=scale*v+R*normals
    world=np.column_stack((np.interp(s0,s,F[:,0]),axes[:,1],np.interp(s0,s,F[:,1])))
    return valid,world,s0,sph,gap


def main():
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    points,poly=bank_material(geo);rr=q['base_radius'];pg['r']=rr;pg['rolling_background']={'left':[q['lo']]*2,'right':[q['hi']]*2,'corner':[.00008,.00008]}
    B=ClosedCarrier(ws[pg['waist']],pg,0.);n=normal_bank(q['directions']).astype(float);n/=np.linalg.norm(n,axis=1)[:,None]
    ts=np.linspace(0.,1.,q['phases']);controls=np.array(q['knots']);knots=np.linspace(0.,1,len(controls))
    controls=np.stack([np.exp(np.interp(ts,knots,np.log(controls[:,j]))) for j in range(2)],axis=1)
    D=[]
    for t,(h,y) in zip(ts,controls):
        phi=.86*(1-t);P=Price(B,points,n,phi,q['initial_sphere']);A,M,E=P.moments(h,y)
        if not D:e0=E;target=M+4*np.pi*rr
        sc=np.sqrt(e0/E);R=(target-sc*M)/(4*np.pi)
        D.append((sc,R,P.S,phi,h,y))
    marks=[]
    for key in ['positive','negative']:
        ar=np.array(pg[key]);marks.extend(np.column_stack((pg['l']*ar[:,0]*np.cos(ar[:,1]),pg['l']*ar[:,0]*np.sin(ar[:,1]))))
    # Material candidates are independent of both physical charts and the weight solver.
    x,y=np.meshgrid(np.arange(-4.6,4.51,.12),np.arange(-4.55,4.56,.12),indexing='ij')
    m=np.unique(np.round(np.vstack((np.column_stack((x.ravel(),y.ravel())),poly,points[::3],marks)),12),axis=0)
    check=ts[::max(1,(len(ts)-1)//8)];ids=np.array([np.argmin(abs(ts-t)) for t in check])
    best=None;short=[]
    physical_cases=q['physical_cases'] if 'physical_cases' in q else [[0.,*c] for c in q['clocks']]
    for delta,th,bias in physical_cases:
        filter=np.arange(len(m));ends={}
        for j in np.r_[ids[0],ids[-1],ids[1:-1]]:
            sc,R,S,ph,h,yy=D[j]
            keep,F,_,_,_=footprint(B,points,m[filter],.86*(1-ts[j])+th*ts[j],bias*ts[j],sc,R+delta,ph,h,yy,S)
            filter=filter[keep]
        for j in [0,-1]:
            sc,R,S,ph,h,yy=D[j]
            keep,F,_,_,_=footprint(B,points,m[filter],.86*(1-ts[j])+th*ts[j],bias*ts[j],sc,R+delta,ph,h,yy,S)
            ends[j]=F
        for j,t in enumerate(ts):
            if j in ids:continue
            sc,R,S,ph,h,yy=D[j]
            keep,*_=footprint(B,points,m[filter],.86*(1-t)+th*t,bias*t,sc,R+delta,ph,h,yy,S)
            filter=filter[keep];ends={k:v[keep] for k,v in ends.items()}
        spectra=[];sol=[]
        for sg in [1,-1]:
            w,tr=witnesses(ends[0],ends[-1],sg,q['iterations']);spectra.append(tr[-1]);sel=np.flatnonzero(w>1e-11)
            sol.append(dict(sgn=sg,coordinates=m[filter[sel]].tolist(),weights=w[sel].tolist(),fit=tr))
        rec=dict(parallel=delta,threshold=.6*(q['initial_sphere']+rr+delta),clock=[th,bias],gated=len(filter),spectra=spectra)
        short.append(rec);print('CLOCK',json.dumps(rec),flush=True)
        if best is None or min(s[0] for s in spectra)-rec['threshold']>best['lower']-best['threshold']:
            best=dict(**rec,lower=min(s[0] for s in spectra),witnesses=sol)
    report=dict(scales=np.array(D).tolist(),best=best,clocks=short,controls=controls.tolist(),target_mean=target)
    (out/'physically-gated-material-measures-and-two-moment-cores.json').write_text(json.dumps(report,indent=2))
    print('BEST GATED MEASURES',json.dumps({k:v for k,v in best.items() if k!='witnesses'}),flush=True)
    for row in best['witnesses']:
        print('SIGNED SUPPORT',row['sgn'],json.dumps(list(zip(row['coordinates'],row['weights']))),flush=True)

if __name__=='__main__':main()
