"""The two accepted neighbor displacements as independent Cartesian modes, with exact diameter witnesses."""
import io,json
from copy import copy
from fractions import Fraction as Q
import numpy as np
from scipy.spatial import ConvexHull,distance
from r894_certified_mass_energy_on_registered_tangent_boxes import interval
from r937_reversible_spatial_neighbor_averages_and_all_six_material_traces import Averages,Bank,DirectedAverage,window,PRODUCT
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import cross,dot,norm2,TAU2,replay_curvature
from r937_repair_the_actual_bvp_contact_and_curvature import put

SOURCE='e53bd700af70a0661e333036bb0a58243576c020792a845f8a2bdc7459053f2a'


class Bands:
    def __init__(self,W,path):
        self.world=W;self.cap=W.registered;self.w=self.cap.w
        with checked(path,SOURCE) as a:
            saved=json.loads(member(a,'summary.json'))
            if saved['actual_input']!=28 or not saved['complete'] or saved['accepted']['model']!='lp-1.0' or saved['accepted']['line']!=.5:
                raise ValueError('missing twenty-ninth Cartesian step')
            with np.load(io.BytesIO(member(a,'actual-smoothed-physical-shape.npz')),allow_pickle=False) as f:
                self.sources=[(*map(Q,r[:-1]),int(r[-1])) for r in f['sources']]
                self.blocks=f['q'].reshape(-1,3,3).copy()
        self.active=[i for i,z in enumerate(self.blocks) if np.any(z)]
        self.groups=np.array([int((r[1]+r[2])/2>Q(1,2)) for r in self.sources])
        if set(self.groups[self.active])!={0,1}:raise ValueError('missing one of the accepted displacement bands')
        self.records=[(*map(float,r[:-1]),r[-1]) for r in self.sources]
        self.q=np.zeros((6,3));self.bank=Bank(self.cap)

    def with_q(self,q):
        f=copy(self);f.q=np.asarray(q,float).reshape(6,3);return f

    def basis(self,t,p):
        t,p=np.broadcast_arrays(t,p);shape=t.shape;t=t.ravel();p=p.ravel();out=np.zeros((len(t),6,6))
        for i in self.active:
            rec=self.records[i];lo,aa,b,hi,h,d,pc,n=rec;use=(t>lo)&(t<hi)
            if not use.any():continue
            v=t[use];u=p[use];Y=self.bank.get(v,u)
            Z=(self.bank.get(v+h,u+2*np.pi*d)+self.bank.get(v-h,u-2*np.pi*d))/2-Y
            w=window(v,u,rec);block=np.stack([sum(c*w[j][:,None]*Z[:,k] for j,k,c in terms) for terms in PRODUCT],axis=1)
            start=3*self.groups[i]
            out[use,:,start:start+3]+=block@self.blocks[i]
        return out.reshape(*shape,6,6)

    def field(self,t,p):
        B=self.basis(t,p)
        return self.bank.get(t,p)+B[...,:3]+B[...,3:]+B@self.q

    def collapsed(self):
        new=self.blocks@(np.eye(3)[None,:,:]+self.q.reshape(2,3,3)[self.groups])
        live=np.flatnonzero(np.any(new!=0.,axis=(1,2)))
        src=[self.sources[i] for i in live]
        f=Averages(self.cap,src).with_q(new[live].reshape(-1,3))
        return f,DirectedAverage(self.world,f)


def fixed_labels(edges,order,n):
    radial=[];last=None
    for i,(a,b) in enumerate(zip(edges[:-1],edges[1:],strict=True)):
        for t in [a+(b-a)*Q(j,order) for j in range(order)]+([b] if i==len(edges)-2 else []):
            if last is None or float(t)>last+1e-13:radial.append(t);last=float(t)
    return [(a,Q(2*i+1,2*n)) for a in radial for i in range(n)]


def band_labels(receipt,order,angles,offset):
    labels=set()
    for b in receipt['radial_bands']:
        lo,hi=map(Q,b['radial_interval']);w=hi-lo
        peaks={Q(z['label'][1]) for z in b['localized_real_kappa']['fixed_point_certificate'] if z['reject']}
        for j in range(order+1):
            y=lo-w*Q(7,8)+w*Q(11,4)*(Q(j)+offset)/order
            for l in range(angles):labels.add((y,(Q(l)+offset)/angles))
        for p in peaks:
            for j in range(2*order+1):
                y=lo-w/3+w*Q(5,3)*(Q(j)+offset)/(2*order)
                for k in range(-2,3):labels.add((y,(p+(Q(k)+offset)/512)%1))
        labels.update(tuple(map(Q,z['label'])) for z in b['localized_real_kappa']['fixed_point_certificate'])
    return sorted(labels)


def points(labels):
    return np.array([float(z[0]) for z in labels]),np.array([float(z[1])*2*np.pi for z in labels])


def diameter_certificate(labels,positions,field):
    R=np.array([1.,1.,-1.])
    fixed=[(Q(0),y,z) for z in (Q(47,40),-Q(47,40)) for y in (Q(4,5),-Q(4,5))]
    X=np.vstack((positions,positions*R,np.array(fixed,float)));hx=ConvexHull(X).vertices
    best=None
    for start in range(0,len(hx),128):
        head=hx[start:start+128];d=distance.cdist(X[head],X[hx],metric='sqeuclidean')
        i,j=np.unravel_index(np.argmax(d),d.shape);offer=(d[i,j],head[i],hx[j])
        if best is None or offer[0]>best[0]:best=offer
    def original(i):
        n=len(labels)
        if i>=2*n:
            a=fixed[i-2*n];return [interval(v) for v in a],['hard',*map(str,a)]
        v=field.directed(*labels[i%n])[0];sg=1 if i<n else -1
        return (v[0],v[1],sg*v[2]),['material',*map(str,labels[i%n]),sg]
    _,i,j=best;X,p=original(i);Y,q=original(j);ds=norm2([a-b for a,b in zip(X,Y,strict=True)])
    rad=max(TAU2,Q(9,10000)*ds.lo)
    return rad,dict(labels=[p,q],distance_squared=[str(ds.lo),str(ds.hi)],radius_squared_lower=str(rad))


def pair_certificate(field,p,q,side,r2):
    X=field.directed(*p);Y=field.directed(*q);n=cross(X[1],X[2])
    d=[Y[0][k]*(side if k==2 else 1)-X[0][k] for k in range(3)];z=dot(n,d)
    val=4*r2*z.sq()-norm2(n)*norm2(d).sq()
    return dict(source=list(map(str,p)),target=list(map(str,q)),side=int(side),sign=1 if z.lo>0 else -1 if z.hi<0 else None,
                defect=[str(val.lo),str(val.hi)],reject=bool(val.lo>0 and norm2(d).lo>0 and norm2(n).lo>0))


def peak_certificates(labels,dense,field,r2):
    cur=[];pairs=[];seen=set()
    for pos in np.argsort(abs(dense.k).ravel())[::-1]:
        i,j=np.unravel_index(pos,dense.k.shape);site=(int(float(labels[i][0])*128),int(float(labels[i][1])*128))
        if site in seen:continue
        seen.add(site);c=replay_curvature(field,labels[i],dense.v[i,:,j]);low,up=map(Q,c['tau2_kappa2'])
        low*=r2/TAU2;up*=r2/TAU2
        c.update(actual_radius_kappa_squared=[str(low),str(up)],actual_radius_reject=low>1);cur.append(c)
        if len(cur)>=5:break
    for side,sg,js,vals in dense.contacts:
        for i in np.argsort(vals)[::-1][:2]:
            j=js[i]
            if np.isfinite(vals[i]):pairs.append(pair_certificate(field,labels[i],labels[j],side,r2))
    return cur,pairs
