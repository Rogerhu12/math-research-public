"""Contract the true dyadic Cartesian donor at each specified height and normal, using validated root exclusion and repeated recentering.""" 
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import json,sys,time
import numpy as np
import r940_distinguish_true_pointwise_focal_obstructions_from_height_and_angle_enclosure_error_on_the_remaining_spindle_cells as probe
import r939_enclose_the_live_supports_of_the_original_negative_shoulder_in_physical_height_and_normal_angle_for_all_five_actual_donor_clocks as native

B,I,p=native.B,native.I,native.p
old_direction=probe.LiveNative
joint=probe.joint
old_quadratic=joint.native_quadratic


def overlap(x,y):
    return I(np.maximum(x.l,y.l),np.minimum(x.h,y.h))


def point(poly,t,u):
    # All barycentric weights enclose their true dyadic values.
    t=t[:,None];u=u[:,None];x=poly
    for _ in range(poly.l.shape[0]-1):x=x[:-1]+t*(x[1:]-x[:-1])
    x=x[0]
    for _ in range(poly.l.shape[1]-1):x=x[:-1]+u*(x[1:]-x[:-1])
    return x[0]


def derivatives(c,ds,du):
    def d(x,axis):
        if axis==0:return (x.l.shape[0]-1)*(x[1:]-x[:-1])/ds
        return (x.l.shape[1]-1)*(x[:,1:]-x[:,:-1])/du
    T=d(c,0);U=d(c,1);A=d(T,0);M=d(T,1);C=d(U,1)
    return [c,T,U,A,M,C],[T,A,M,d(A,0),d(A,1),d(M,1)],[U,M,C,d(A,1),d(M,1),d(C,1)]


def pair_inverse(table,ring,cols,target_z,x,y):
    c,ref,ds,du=B.controls2(table,ring,cols)
    pol,px,py=derivatives(c,ds,du)
    full=[B.hull(f) for f in pol];full[0]=full[0]+ref
    dx=[B.hull(f)*ds for f in px];dy=[B.hull(f)*du for f in py]
    a=I(np.zeros(len(cols)),np.ones(len(cols)));b=a
    keep=np.ones(len(cols),bool)
    def centered(a,b):
        m=I(a.mid());n=I(b.mid())
        P=[point(v,m,n) for v in pol];P[0]=P[0]+ref
        W=[overlap(f,h+g*(a-m)[:,None]+k*(b-n)[:,None]) for f,h,g,k in zip(full,P,dx,dy)]
        return m,n,P,W
    for _ in range(7):
        m,n,P,W=centered(a,b);X,T,U,A,M,C=W
        unit=B.cross(P[2],P[1])
        f=P[0][:,2]-target_z;h=x*unit[:,1]-y*unit[:,0]
        radial=B.cross(M,T)+B.cross(U,A);angular=B.cross(C,T)+B.cross(U,M)
        A0=T[:,2]*ds;B0=U[:,2]*du[:,0];C0=(x*radial[:,1]-y*radial[:,0])*ds;D0=(x*angular[:,1]-y*angular[:,0])*du[:,0]
        alpha,beta,gamma,delta=(k.mid() for k in (A0,B0,C0,D0));det=alpha*delta-beta*gamma
        safe=np.where((det!=0)&np.isfinite(det),det,1.)
        aa,bb,cc,dd=[I(np.where(np.isfinite(v/safe),v/safe,0.)) for v in (delta,-beta,-gamma,alpha)]
        da=a-m;db=b-n
        new_a=overlap(a,m-aa*f-bb*h+(1-aa*A0-bb*C0)*da+(-aa*B0-bb*D0)*db)
        new_b=overlap(b,n-cc*f-dd*h+(-cc*A0-dd*C0)*da+(1-cc*B0-dd*D0)*db)
        keep&=(new_a.l<=new_a.h)&(new_b.l<=new_b.h)
        if not np.any(keep):return None
        a=I(np.where(keep,new_a.l,.5),np.where(keep,new_a.h,.5))
        b=I(np.where(keep,new_b.l,.5),np.where(keep,new_b.h,.5))
    W=[f[keep] for f in centered(a,b)[3]]
    # The source carries the outward horizontal normal; the antipodal stationary point is separate.
    m=B.cross(W[2],W[1]);valid=(x[keep]*m[:,0]+y[keep]*m[:,1]).h>0
    if not np.any(valid):return None
    return np.flatnonzero(keep)[valid],native.entries([w[valid] for w in W])[0]


class Direct(old_direction):
    def __init__(self,src):
        super().__init__(src);self.memo={};self.calls=self.hits=self.pairs=0
        with np.load(src/'shared-initial-complete-support-targets-and-native-nodal-jets.npz') as z:
            table=np.moveaxis(z['native_nodes'],3,2)
            self.original=SimpleNamespace(table=table,grid=z['native_rad'],angle=z['native_grid'],count=table.shape[1])
        idx=[];jdx=[];X=[];N=[]
        for i in range(len(self.original.grid)-1):
            for j0 in range(0,self.original.count,128):
                js=np.arange(j0,min(self.original.count,j0+128))
                c,ref,ds,du=B.controls2(self.original,i,js)
                z=(B.hull(c)+ref)[:,2]
                k=np.flatnonzero((z.l<=self.H[-1])&(z.h>=self.L[0]))
                if not len(k):continue
                W=B.surface(c[:,:,k],ref[k],ds,du[k]);n=B.cross(W[2],W[1])
                idx.extend(np.full(len(k),i));jdx.extend(js[k]);X.append(z[k]);N.append(n)
        self.ring=np.asarray(idx,int);self.column=np.asarray(jdx,int)
        join=lambda a:I(np.concatenate([d.l for d in a]),np.concatenate([d.h for d in a]))
        self.zz=join(X);self.nn=join(N)

    def direction(self,z,x,y,ids=None):
        key=(float(z.l),float(z.h),*[np.asarray(a).tobytes() for a in (x.l,x.h,y.l,y.h)])
        if key in self.memo:
            self.hits+=1
            return self.memo[key]
        old=super().direction(z,x,y,ids);self.calls+=1
        eligible=np.flatnonzero((self.zz.l<=z.h)&(self.zz.h>=z.l))
        n=self.nn[eligible]
        cut=x[:,None]*n[:,1]-y[:,None]*n[:,0]
        dot=x[:,None]*n[:,0]+y[:,None]*n[:,1]
        q,j=np.nonzero((cut.l<=0)&(cut.h>=0)&(dot.h>0));source=eligible[j]
        self.pairs+=len(source);L=np.full((6,len(x.l)),np.inf);H=-L.copy()
        for ring in np.unique(self.ring[source]):
            sel=np.flatnonzero(self.ring[source]==ring);query=q[sel];js=self.column[source[sel]]
            rr=pair_inverse(self.original,int(ring),js,z,x[query],y[query])
            if rr is None:continue
            k,val=rr
            for d,row in enumerate(val):
                np.minimum.at(L[d],query[k],row.l);np.maximum.at(H[d],query[k],row.h)
        V=[overlap(k,I(a,b)) for k,a,b in zip(old,L,H)]
        if any(np.any(k.l>k.h) for k in V):raise ArithmeticError("A directed native support inverse lost a true source point")
        self.memo[key]=V
        return V


def point_quadratic(tbl,z,x,y,c,s):
    h=tbl.direction(z,x,y)
    known=old_quadratic(tbl,z,x,y,c,s)
    return joint.intersection(known,c.sq()*h[2]+2*c*s*h[4]+s.sq()*h[5])


def selected(cfg,src,out,test,n,unused):
    data=json.loads((src/'signed-focal-representative-centers-and-directional-subcells.json').read_text())
    rows=[a for a in data if a['center'][0]<=0]
    if len(rows)!=18:raise ArithmeticError("The original eighteen ambiguous point intervals changed")
    done=[];start=time.perf_counter()
    for i in sorted(set(v['row'] for v in rows)):
        rr=[v for v in rows if v['row']==i]
        l,u=map(Q,rr[0]['z']);z=(l+u)/2
        res=test(z,z,np.array([a['sector'] for a in rr]),n,True)
        for k,a in enumerate(rr):
            done.append(dict(row=i,angle=a['sector'],old=a['center'],new=[float(res['low'][k]),float(res['high'][k])],
                             necessary_excluded=bool(res['excluded_at_required'][k])))
        print("REGISTERED_TRUE_FOCAL_POINT",i,len(done),done[-1],flush=True)
    table=old_direction.last
    report=dict(points=len(done),strict_positive=sum(v['new'][0]>0 for v in done),strict_negative_at_goal=sum(v['new'][1]<0 for v in done),
                strict_negative_at_necessary=sum(v['necessary_excluded'] for v in done),distinct_queries=table.calls,repeat_queries=table.hits,
                candidate_source_pairs=table.pairs,seconds_after_setup=time.perf_counter()-start,rows=done)
    (out/'exact-points-after-true-biquintic-inversion.json').write_text(json.dumps(report,allow_nan=False))
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_CENTERED_MATERIAL_INVERSE',json.dumps(report),flush=True)


if __name__=='__main__':
    probe.LiveNative=Direct
    joint.native_quadratic=point_quadratic
    probe.main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]),selected)
