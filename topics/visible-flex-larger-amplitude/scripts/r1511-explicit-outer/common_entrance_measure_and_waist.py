"""Joint physical frame and fixed ruling-measure bound on the R1594 meridian.

An outer polygon contains every allowed pair of signed principal curvatures.
The convex combinations in each cell use the same directional frame for both
radial motion and normal motion. The two physical hemispheres share the normal
at their actual waist. The time-independent input is the nominal metric.
Grid solutions are diagnostics, with all positions measured in physical units.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.integrate import quad
import free_cartesian_polar_disk as world

OUT=Path("ruling_shape_native")
OUT.mkdir(exist_ok=True)


def cells(per_unit):
    out=[]
    for sec,lo,hi in ((0,0.,.75),(1,.75,1.25),(2,1.25,world.R2-.25),
                      (3,world.R2-.25,world.R2+.25),(4,world.R2+.25,world.R3),(5,0.,1.)):
        cuts=[lo,hi]
        if sec in (1,3,5):
            cuts=[lo,lo+.09*(hi-lo),lo+.91*(hi-lo),hi]
        def geometry(x):
            if sec==0:
                p=1/np.hypot(1.,.6*x);return p,.6*x*p,.6*p**3,1/p
            return world.geo(sec,x)
        def radius(x):
            if sec!=5:return x
            return world.R3+quad(lambda t:geometry(t)[0]*world.TURN,0,x,
                                 epsabs=1e-12,points=[v for v in (.09,.91) if v<x])[0]
        for a,b in zip(cuts[:-1],cuts[1:]):
            natural=world.TURN if sec==5 else 1.
            n=max(1,int(np.ceil(per_unit*(b-a)*natural)))
            mesh=np.linspace(a,b,n+1)
            for x,y in zip(mesh[:-1],mesh[1:]):
                mid=(x+y)/2;p,nu,km,sp=geometry(mid);r=radius(mid)
                ds=(y-x)*sp
                out.append((sec,ds,p/r,km*nu/r,nu,r))
    return out


def vertices(K,C,modes,scope):
    # Convex hull of the enclosed rectangular pieces contains (k,K/k).
    # For each sign and log cell, take all corners. Vertices on axes cover K=0.
    # This is valid at either sign of Gauss curvature, including a flat cell.
    if abs(K)<1e-16:
        return [(C,0.),(-C,0.),(0.,C),(0.,-C)]
    k0=abs(K)/C
    if k0>C+1e-10:raise ValueError("target curvature exceeds actual bound")
    ks=np.geomspace(max(k0,1e-22),C,modes+1)
    signs=[1.] if scope=="positive" else [1.,-1.]
    pts=set()
    for sign in signs:
        for k,l in zip(ks[:-1],ks[1:]):
            for root in (k,l):
                for other in (K/k,K/l):
                    pts.add((sign*root,sign*other))
    from scipy.spatial import ConvexHull
    pts=np.array(sorted(pts));h=ConvexHull(pts)
    return [tuple(pts[i]) for i in h.vertices]


class Rows:
    def __init__(self):
        self.i=[];self.j=[];self.x=[];self.rhs=[]
    def add(self,items,b=0.):
        row=len(self.rhs)
        for j,x in items:
            if x:
                self.i.append(row);self.j.append(j);self.x.append(float(x))
        self.rhs.append(float(b))
    def matrix(self,nv):
        return coo_matrix((self.x,(self.i,self.j)),shape=(len(self.rhs),nv)).tocsr()


def solve(per,kg,angle,caprate,scope,diameter,ruled,radial_bins):
    data=cells(per);nc=len(data);nv=2*(nc+1)
    eq=Rows();ub=Rows();cost={};bounds=[(-1.,1.)]*nv
    W=lambda i:2*i
    B=lambda i:2*i+1
    eq.add([(W(0),1.)]);eq.add([(B(nc),1.)])
    dirs=[(np.cos(2*np.pi*i/angle),np.sin(2*np.pi*i/angle)) for i in range(angle)]
    for i,(sec,ds,pr,K,nu,r) in enumerate(data):
        C=(caprate if sec==0 and caprate else 10/diameter)
        if scope=="waist" and sec==5:which="positive"
        elif scope=="cap+" and K>0:which="positive"
        elif scope=="cap-" and K>0 and sec==5:which="positive"
        else:which="both"
        if caprate and sec==0:
            # Sharp true trace envelope for the R1616 free-disk class.
            D=1+.36*r*r;t0=2*r
            F=1/11+(.020*t0/1.52+.36*t0*t0*.14**2)/(1-(1+.36*1.52**2/2)*.14)
            mu=D*min(.14,F);s=.6/np.sqrt(D)
            trace=s*(2*(1+mu**2)/(1-mu**2)-
                     (1-1/D)*(1-mu)/(1+mu))
            C=min(C,(trace+np.sqrt(max(0.,trace**2-4*K)))/2)
        vs=vertices(K,C,kg,which)
        if scope=="cap-" and sec!=5 and K>0:
            vs=[(-x,-y) for x,y in vertices(K,C,kg,"positive")]
        head=nv
        for k,n in vs:
            u,z,t=nv,nv+1,nv+2;nv+=3
            bounds.extend([(-1.,1.),(-1.,1.),(0.,1.)])
            for a,b in dirs:ub.add([(u,a),(z,b),(t,-1.)])
        ub.add([(head+3*j+2,1.) for j in range(len(vs))],1.)
        us=[(head+3*j,1.) for j in range(len(vs))]
        zs=[(j+1,1.) for j,x in us]
        eq.add(us+[(W(i),-.5),(W(i+1),-.5)])
        eq.add(zs+[(B(i),-.5),(B(i+1),-.5)])
        eq.add([(z,ds*k) for (z,_),(k,n) in zip(zs,vs)]+[(W(i),1.),(W(i+1),-1.)])
        eq.add([(u,-ds*k) for (u,_),(k,n) in zip(us,vs)]+[(B(i),1.),(B(i+1),-1.)])
        eq.add([(z,n) for (z,_),(k,n) in zip(zs,vs)]+[(W(i),-.5*pr),(W(i+1),-.5*pr)])
        for j in (i,i+1):cost[W(j)]=cost.get(W(j),0.)-ds
    # Split the actual entrance measure once in sqrt(y), using the same mass
    # at all later radii. For f(t)=t*sqrt(1-k^2+k^2*t^2), f''=k*(3b-b^3)
    # where b=k*t/sqrt(1-k^2+k^2*t^2). Hence interpolation error <= 1/(4N^2).
    for sec in ([2] if ruled=="first" else [2,4]):
        idx=[i for i,row in enumerate(data) if row[0]==sec]
        start=idx[0];inner=1.25 if sec==2 else world.R2+.25
        p,_,_,_=world.geo(sec,inner);C=10/diameter;scale=C*inner/p
        mm=(1+(1-p*p)/(C*C*inner*inner))/2
        radius=inner
        err=1/(4*radial_bins**2)
        latent=[]
        for sig in (-1.,0.,1.):
            for t in (np.linspace(0.,1.,radial_bins+1) if sig else [0.]):
                u,z,mass=nv,nv+1,nv+2;nv+=3
                bounds.extend([(-1.,1.),(-1.,1.),(0.,1.)])
                for a,b in dirs:ub.add([(u,a),(z,b),(mass,-1.)])
                latent.append((sig,t,u,z,mass))
        eq.add([(m,1.) for _,_,_,_,m in latent],1.)
        eq.add([(u,1.) for _,_,u,_,_ in latent]+[(W(start),-1.)])
        eq.add([(z,1.) for _,_,_,z,_ in latent]+[(B(start),-1.)])
        # n is of one sign at each noncharacteristic inner circle separately.
        # The R1608 integrated Codazzi inequality bounds its mean absolute value.
        ub.add([(m,abs(sig)*t*t) for sig,t,_,_,m in latent],mm+err)
        for i in [start]+[j+1 for j in idx]:
            if i!=start:radius+=data[i-1][1]*p
            k=min(1.,inner/radius)
            items=[(z,scale*sig*t*np.sqrt(1-k*k+k*k*t*t)) for sig,t,_,z,_ in latent]
            ub.add(items+[(W(i),-1.)],scale*err)
            ub.add([(j,-x) for j,x in items]+[(W(i),1.)],scale*err)
    c=np.zeros(nv)
    for j,x in cost.items():c[j]=x
    res=linprog(c,A_ub=ub.matrix(nv),b_ub=ub.rhs,A_eq=eq.matrix(nv),b_eq=eq.rhs,
                bounds=bounds,method="highs",options={"time_limit":270})
    summary=dict(cells=nc,per=per,curvatureBins=kg,angle=angle,capC=caprate,ellipseSign=scope,cones=ruled,latentBins=radial_bins,
                 diameter=diameter,status=res.status,message=res.message)
    if res.success:
        den=2*sum(ds*nu for sec,ds,pr,K,nu,r in data)
        summary.update(chord=float(-res.fun),reference=float(den),
                       excess=float(-res.fun-den-4.71),
                       capNormal=float(res.x[B(0)]),waistSpeed=float(res.x[W(nc)]),
                       eqError=float(np.max(np.abs(res.eqlin.residual))))
        trajectory=[(j,float(res.x[W(j)]),float(res.x[B(j)])) for j in range(nc+1)]
    else:trajectory=[]
    return summary,trajectory


def main():
    rows=[]
    for ruled in ("first","both"):
        for cap in (0.,.844):
            for per,bins,angles,latent in ((9,4,16,24),(22,10,40,60)):
                s,x=solve(per,bins,angles,cap,"waist",11.386,ruled,latent)
                print("RULING-FRAME",json.dumps(s),flush=True)
                rows.append(dict(summary=s,trajectory=x))
    (OUT/"joint_frames.json").write_text(json.dumps(rows))
if __name__=="__main__":main()
