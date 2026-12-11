"""Evaluate plane-section return lengths on finite three-dimensional convex outer bodies."""
import json,sys,itertools
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,HalfspaceIntersection
from scipy.optimize import linprog
from r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll import (
    ClosedCarrier,load_single,Price,normal_bank,bank_material,rotate)
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import Boundary


def normalize(v):
    return v/np.linalg.norm(v,axis=-1)[...,None]


def real_positions(B,marks,clock,t,s,R):
    v=np.linspace(B.lo+.00009,B.hi-.00009,18001);V,T,_=B.base(v)
    a=np.unwrap(np.arctan2(T[:,1],T[:,0]));k=clock[1]*t
    uv=rotate(marks,.86*(1-t)+clock[0]*t)
    arclength=s*(v-B.r*a)+R*a+k
    assert np.all(np.diff(arclength)>0) and uv[:,0].min()>arclength[0] and uv[:,0].max()<arclength[-1]
    foot=np.interp(uv[:,0],arclength,v);V,T,_=B.base(foot)
    N=np.column_stack((T[:,1],np.zeros(len(T)),-T[:,0]))
    X=s*np.column_stack((V[:,0],uv[:,1]/s,V[:,1]))+R*N
    return X,N


def planes(B,P,h,y,s,R):
    # The raw kernel belongs to each of these primitive half-spaces. Sampled
    # transverse supports have a Lipschitz upper error of half a sample gap.
    n=P.ns;cos=P.cyl[:,:3];cross=B.contour(np.arange(16384)*B.period/16384)[0]
    hc=np.max(cross@cos[:,[0,2]].T,axis=0)+B.period/32768+1e-7
    d=np.sqrt(h*h*(n[:,0]**2+n[:,2]**2)+y*y*n[:,1]**2)
    ns=np.vstack((cos,n));hs=np.r_[hc,np.minimum(P.sphere,P.hp+d)]
    lp=linprog([0.,0.,0.,-1.],A_ub=np.c_[ns,np.ones(len(ns))],b_ub=hs,bounds=[(None,None)]*4)
    assert lp.success and lp.x[3]>.001
    V=HalfspaceIntersection(np.c_[ns,-hs],lp.x[:3]).intersections
    assert np.isfinite(V).all()
    # Tighten an offset of an intersection using the support of the raw
    # outer polyhedron, including in oblique directions at its edges.
    hnew=np.min(np.stack((hs,np.max(V@ns.T,axis=0)+1e-8)),axis=0)
    return ns,s*hnew+R+5e-8


def section(ns,hs,P,Q,w):
    v=normalize(Q-P);o=(P+Q)/2;project=ns@np.column_stack((v,w))
    right=hs-ns@o
    # The chord lies on a supporting facet when both endpoints share it.
    common=(abs(right)<5e-9)&(abs(project[:,0])<1e-8)&(np.linalg.norm(project,axis=1)>1e-8)
    if np.any(common):return float(np.linalg.norm(Q-P)),0
    if np.min(right)<-5e-6:return np.inf,-1
    keep=right>1e-10;U=project[keep]/right[keep,None]
    H=ConvexHull(U);idx=H.vertices;u=U[idx];up=np.roll(u,-1,axis=0)
    det=u[:,0]*up[:,1]-u[:,1]*up[:,0]
    if np.min(det)<=0:return np.inf,-2
    S=np.column_stack((up[:,1]-u[:,1],u[:,0]-up[:,0]))/det[:,None]
    # In the plane the two endpoints are (-L/2,0),(L/2,0). A convex polygon
    # containing the open chord meets each side of its line in one boundary chain.
    # Include the endpoints explicitly even if a sliced polytope vertex equals the foot.
    L=np.linalg.norm(Q-P)/2;cost=[]
    for sign in (1.,-1.):
        V=S[sign*S[:,1]>1e-12]
        if not len(V):cost.append(2*L);continue
        a=np.arctan2(sign*V[:,1],V[:,0])
        V=V[np.argsort(-a)]
        chain=np.vstack(([-L,0.],V,[L,0.]))
        cost.append(np.linalg.norm(np.diff(chain,axis=0),axis=1).sum())
    return float(min(cost)),int(np.argmin(cost))


def gains(X,N,pd,azimuths):
    n=len(X);m=X.shape[1];report=[];unresolved=0
    for i,j in itertools.combinations(range(m),2):
        chords=np.linalg.norm(X[:,i]-X[:,j],axis=1);target=int(np.argmax(chords));best=None
        for t,(planes,supports) in enumerate(pd):
            P,Q=X[t,i],X[t,j];v=normalize(Q-P)
            w=normalize(np.cross(v,np.eye(3)[np.argmin(abs(v))]));f=np.cross(v,w)
            nn=np.vstack((planes,N[t,i],N[t,j]));kk=np.r_[supports,N[t,i]@P,N[t,j]@Q]
            for a in azimuths:
                cost,side=section(nn,kk,P,Q,np.cos(a)*w+np.sin(a)*f)
                if side<0:
                    unresolved+=1;continue
                gap=float(chords[target]-cost)
                if best is None or gap>best['gap']:
                    best=dict(gap=gap,path=cost,chord=float(chords[target]),start=t,end=target,pair=[i,j],angle=float(a),side=side)
        if best is not None:report.append(best)
    report.sort(key=lambda d:-d['gap'])
    return report,unresolved


def main():
    q=json.loads(Path(sys.argv[1]).read_text());cloudcfg=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];initial=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    cloud,_=bank_material(cloudcfg);ns=normalize(normal_bank(q['directions']).astype(float))
    raw=np.asarray(Boundary(ws[initial['waist']],initial).waist['k'])
    tvals=np.linspace(0.,1.,q['phases']);angles=np.linspace(0.,np.pi,q['planes'],endpoint=False)
    for name,obj in q['worlds'].items():
        fa,lo,hi,delta=obj['curve'][:4];r=.955;pg=dict(initial,r=r)
        pg['zero_based_curvature_changes']={str(i):float(k*fa) for i,k in enumerate(raw)}
        pg['rolling_background']={'left':[lo]*2,'right':[hi]*2,'corner':[.00008]*2}
        B=ClosedCarrier(ws[pg['waist']],pg,0.);marks=np.unique(np.asarray(obj['marks']),axis=0)
        knots=np.asarray(q['knots']).copy()
        if len(obj['curve'])>4:knots[-3:]=obj['curve'][4:6]
        axes=np.stack([np.exp(np.interp(tvals,np.linspace(0,1,len(knots)),np.log(knots[:,i]))) for i in range(2)],axis=1)
        normals=[];positions=[];envelope=[];moments=[]
        for j,(t,(h,y)) in enumerate(zip(tvals,axes)):
            P=Price(B,cloud,ns,.86*(1-t),3.77);a,m,E=P.moments(h,y)
            if j==0:E0=E;m0=m
            s=np.sqrt(E0/E);R=r+delta+(m0-s*m)/(4*np.pi)
            X,N=real_positions(B,marks,obj['clock'],t,s,R)
            positions.append(X);normals.append(N);envelope.append(planes(B,P,h,y,s,R));moments.append([a,m,s,R])
        rr,miss=gains(np.asarray(positions),np.asarray(normals),envelope,angles)
        assert rr
        record=dict(marks=marks.tolist(),moments=moments,worst=rr[0],all_pairs=rr,unresolved=miss)
        (out/(name+'-three-dimensional-return-lengths.json')).write_text(json.dumps(record,indent=2))
        print('PHYSICAL SECTION RETURNS',name,json.dumps({'worst':rr[0],'marks':marks[rr[0]['pair']].tolist(),
            'positive':sum(z['gap']>1e-6 for z in rr),'pairs':len(rr),'miss':miss}),flush=True)
if __name__=='__main__':main()
