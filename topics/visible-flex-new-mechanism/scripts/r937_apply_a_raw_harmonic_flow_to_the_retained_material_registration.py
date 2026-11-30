"""Apply a raw-coordinate boundary harmonic proposal to the actual registered Cartesian surface."""
import numpy as np
from collections import OrderedDict
from r937_saved_harmonic_potential_and_clamped_material_flow import from_saved_harmonic,flow
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push
from r937_global_cartesian_and_retained_peak_columns_at_one_material_state import Registered
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,pack


class Maps:
    def __init__(self,vel,amount,steps):
        self.vel=vel;self.amount=float(amount);self.steps=int(steps);self.stored=OrderedDict()

    def at(self,t,p):
        x=np.column_stack((t,p))
        key=(np.ascontiguousarray(t).tobytes(),np.ascontiguousarray(p).tobytes())
        if key in self.stored:
            self.stored.move_to_end(key)
            return self.stored[key]
        if self.amount:
            ans=flow(self.vel,x,self.amount,self.steps)[:3]
        else:
            ans=(x,np.broadcast_to(np.eye(2),(len(t),2,2)),np.zeros((len(t),2,2,2)))
        self.stored[key]=ans
        if len(self.stored)>80:self.stored.popitem(last=False)
        return ans


class FlowField:
    def __init__(self,physical,charts):
        self.source=physical;self.map=charts;self.w=physical.w

    def field(self,t,p):
        if not self.map.amount:return self.source.field(t,p)
        t,p=np.broadcast_arrays(t,p);shape=t.shape;t=t.ravel();p=p.ravel();out=[]
        for k in range(0,len(t),192):
            sl=slice(k,k+192)
            x,D,H=self.map.at(t[sl],p[sl])
            Z=self.source.field(x[:,0],x[:,1])
            out.append(push(Z,D,H,0.))
        return np.concatenate(out).reshape(*shape,6,3)

class RawRead(FlowField):
    def __init__(self,physical,charts):
        super().__init__(physical,charts)
        self.cap=FlowField(physical.cap,charts);self.q=physical.q;self.b=physical.b

    def with_q(self,q):
        return RawRead(self.source.with_q(q),self.map)

    def columns(self,t,p,kind):
        if not self.map.amount:return self.source.columns(t,p,kind)
        x,D,H=self.map.at(t,p)
        U=self.source.basis(x[:,0],x[:,1]);F=U[:,1:3]
        if kind==0:return U[:,0]
        if kind<3:return np.einsum('nai,na->ni',F,D[:,:,kind-1],optimize=True)
        i,j=((0,0),(0,1),(1,1))[kind-3];V=U[:,[3,4,4,5]].reshape(len(t),2,2,-1)
        return (np.einsum('nabi,na,nb->ni',V,D[:,:,i],D[:,:,j],optimize=True)
                +np.einsum('nai,na->ni',F,H[:,:,i,j],optimize=True))

    def basis(self,t,p):
        if not self.map.amount:return self.source.basis(t,p)
        return np.stack([self.columns(t,p,i) for i in range(6)],axis=1)


def verify(raw,chart,raw_baseline):
    sites=LEFT+SPAN*np.array([.00313,.00986,.04831,.13971,.34984,.54371,.78081,.94672,.98862,.99767])
    p=2*np.pi*np.array([.0412,.18696,.418922,.51143,.61863,.72107,.84332,.9176,.0563,.31754])
    labels=chart.field(sites,p)[0]
    old=Registered(raw_baseline,chart)
    new=Registered(raw,chart)
    Z=new.field(*labels.T);base=old.field(*labels.T)
    checks=[]
    for seed in (937131,937229):
        u=np.random.default_rng(seed).normal(size=labels.shape);u/=np.linalg.norm(u,axis=1)[:,None];u[:,0]*=SPAN
        first=np.einsum('ni,nij->nj',u,Z[:,1:3]);second=u[:,:1]**2*Z[:,3]+2*u[:,:1]*u[:,1:]*Z[:,4]+u[:,1:]**2*Z[:,5]
        errors=[]
        for h in (2.e-5,5.e-6):
            zl=new.field(*(labels-h*u).T);zr=new.field(*(labels+h*u).T)
            D=(zr[:,0]-zl[:,0])/(2*h)
            H=np.einsum('ni,nij->nj',u,zr[:,1:3]-zl[:,1:3])/(2*h)
            errors.append([float(np.linalg.norm(d-ref)/max(1.,np.linalg.norm(ref))) for d,ref in ((D,first),(H,second))])
        checks.append(dict(seed=seed,errors=errors,passes=min(max(e) for e in errors)<3.e-4))
    return dict(actual_composed_inverse_and_harmonic=checks,maximum_six_change=float(np.max(abs(Z-base))),
                labels_are_the_actual_previous_registered_material=True)


def compare_on_original_labels(S,C,M,grids,velocity,amount,steps):
    from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import pullback
    mapped=RawRead(S,Maps(velocity,amount,steps));records=[]
    for grid in grids:
        scores=[];residual=[];minimum=np.inf
        for start in range(0,len(grid.t),192):
            sl=slice(start,start+192);t,p=grid.t[sl],grid.p[sl]
            dst,D,H=mapped.map.at(t,p)
            G=grid.P[sl] if isinstance(grid,NamedLatitudeGrid) else pullback(C,M,t,p,actual=True)
            # Same original label C(t,p) for both signs and every candidate;
            # flow maps into the RAW world where the saved harmonic trial was measured.
            T=push(S.field(dst[:,0],dst[:,1]),D,H,0.)[:,1:3]
            eta,res=pack(T@T.swapaxes(1,2),G)
            scores.extend(eta)
            residual.extend(np.sum(res*res,axis=1));minimum=min(minimum,float(np.min(np.linalg.det(D))))
        imax=int(np.argmax(scores))
        records.append(dict(eta=float(scores[imax]),rms=float(np.sqrt(grid.w@residual)),
                            raw_location=[float(grid.t[imax]),float(grid.p[imax])],
                            material_location=C.field(grid.t[imax:imax+1],grid.p[imax:imax+1])[0][0].tolist(),
                            minimum_sampled_map_determinant=minimum))
    return mapped,records


class NamedLatitudeGrid:
    """Fixed material labels and their inverse images under the original retained chart."""

    def __init__(self,raw,chart,material,radial,n,offset):
        self.material_r=np.repeat(radial,n)
        self.material_p=np.tile(2*np.pi*(np.arange(n)+offset)/n,len(radial))
        if np.any(chart.q):
            back=[chart.inverse(self.material_r[j:j+192],self.material_p[j:j+192]) for j in range(0,len(self.material_r),192)]
            self.t,self.p=(np.concatenate([b[k] for b in back]) for k in (0,1))
        else:self.t,self.p=self.material_r.copy(),self.material_p.copy()
        vals=chart.field(self.t,self.p);err=np.max(abs(vals[0]-np.column_stack((self.material_r,self.material_p))))
        if not np.isfinite(err) or err>1.e-9:raise ArithmeticError('a named material latitude has the wrong inverse')
        self.w=np.full(len(self.t),1./len(self.t));self.rule=[n,offset]
        G=material.matrix(radial,True)[0]
        self.P=vals[1].swapaxes(1,2)@np.repeat(G,n,axis=0)@vals[1]
        self.attach(raw)

    def attach(self,raw):
        self.Y=raw.cap.field(self.t,self.p)
        self.columns=np.stack([raw.columns(self.t,self.p,k) for k in (1,2)],axis=1)

    def report(self,raw):
        T=self.Y[:,1:3]+self.columns@raw.q
        eta,v=pack(T@T.swapaxes(1,2),self.P);j=int(np.argmax(eta))
        return dict(rule=self.rule,points=len(eta),eta=float(eta[j]),rms=float(np.sqrt(self.w@(v*v).sum(axis=1))),
                    location=[float(self.t[j]),float(self.p[j])],
                    material_location=[float(self.material_r[j]),float(self.material_p[j])])

def fixed_latitudes(raw,chart,material,old):
    from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import mesh
    source=[float(x) for x in mesh() if LEFT<=float(x)<=RIGHT]
    extra=[chart.field(np.array([u]),np.array([v]))[0][0,0] for u,v in [z['location'] for z in old]]
    r=np.unique(np.clip(np.r_[source,extra,LEFT+SPAN*np.r_[np.linspace(0.,1.,25),.003,.007,.012,.024,.044,.968,.989]],LEFT,RIGHT))
    return [NamedLatitudeGrid(raw,chart,material,r,n,off) for n,off in ((48,.17),(73,.41))]

def latitude_directions(grid,raw):
    """At fixed true material labels only Cartesian coefficients vary. Use G at the original label."""
    from r937_fixed_chart_gram_cones_and_joint_rolling_spectral_planes import Bundle
    T=grid.Y[:,1:3]+grid.columns@raw.q
    L=np.linalg.inv(np.linalg.cholesky(grid.P))
    eig,axes=np.linalg.eigh(L@(T@T.swapaxes(1,2))@L.swapaxes(1,2))
    chosen=[]
    for j,sign in ((0,-1),(1,1)):
        c=sign*(eig[:,j]-1)
        sites=np.arange(len(c)).reshape(-1,grid.rule[0])
        ids=np.unique(np.r_[np.argsort(c)[-60:],sites[np.arange(len(sites)),np.argmax(c[sites],axis=1)]])
        chosen.extend((int(i),j,sign) for i in ids)
    ix,j,sign=np.asarray(chosen).T
    v=np.einsum('nji,nj->ni',L[ix],axes[ix,:,j])
    tangent=np.einsum('ni,nib->nb',v,T[ix])
    db=np.einsum('ni,nik->nk',v,grid.columns[ix])
    J=(2*sign[:,None,None]*db[:,:,None]*tangent[:,None,:]).reshape(len(ix),-1)
    values=sign*(eig[ix,j]-1);selected=np.linspace(0,len(ix)-1,20,dtype=int);ii=ix[selected]
    probes=[]
    for seed in (9374113,9374117):
        d=np.random.default_rng(seed).normal(size=raw.q.shape);d/=np.linalg.norm(d)
        analytic=J[selected]@d.ravel();errors=[]
        for h in (1.e-6,2.5e-7):
            sides=[]
            for sg in (-1,1):
                moved=raw.with_q(raw.q+sg*h*d).field(grid.t[ii],grid.p[ii])[:,1:3]
                along=np.einsum('ni,nib->nb',v[selected],moved)
                sides.append(sign[selected]*(np.sum(along*along,axis=1)-1))
            errors.append(float(np.linalg.norm((sides[1]-sides[0])/(2*h)-analytic)/max(1.,np.linalg.norm(analytic))))
        probes.append(dict(seed=seed,errors=errors,passes=bool(np.isfinite(errors).all() and min(errors)<3.e-4)))
    return Bundle(values,J,'fixed_metric',float(abs(eig-1).max())),probes
