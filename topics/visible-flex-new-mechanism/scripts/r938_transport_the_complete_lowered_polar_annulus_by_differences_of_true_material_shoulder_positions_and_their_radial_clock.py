"""Attach a longer physical shoulder by transporting the previous complete three-dimensional annulus."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
import r938_continue_the_true_constant_negative_shoulder_and_splice_its_whole_material_position_and_metric_to_the_lowered_polar_world as extension
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring
from r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface import compose


def step(q,a,b):
    return np.stack(extension.smooth(q,a,b))


def prod(f,g):
    return np.stack((f[0]*g[0],f[1]*g[0]+f[0]*g[1],f[2]*g[0]+2*f[1]*g[1]+f[0]*g[2]))


def mix(f,g,w):
    return f+prod(w,g-f)


def spatial_mix(f,g,w):
    d=g-f
    Z=f+w[0][None,:,None]*d
    Z[1]+=w[1,:,None]*d[0]
    Z[3]+=2*w[1,:,None]*d[1]+w[2,:,None]*d[0]
    Z[4]+=w[1,:,None]*d[2]
    return Z


class Transport:
    """All radial derivatives are in the old material coordinate before the final scalar inverse."""
    def __init__(self,old,clock,L,arguments):
        self.old=old
        self.clock=clock
        self.L=L
        start,end,roll,recover=arguments
        self.qa=.20/L
        self.delta=(start-.50)/L
        self.end=end
        self.roll=roll/L
        self.recover=recover/L
        if self.delta<=0 or 1-1.875*self.delta/(end-self.qa)<=.25:
            raise ValueError('Nonpositive registered radial-speed lower bound')
        if start+roll/2>.638 or .5+roll/2>.638:
            raise ValueError('Guide would leave the stored continuation')

    def labels(self,q):
        a=self.qa
        up=step(q,.18*a,.90*a);down=step(q,a,self.end)
        down=-down;down[0]+=1
        e=self.delta*prod(up,down);e[0]+=q;e[1]+=1
        return e

    def shifts(self,q):
        a=self.qa;left=q<=a
        ref=self.labels(q)
        s=np.stack(extension.capped(q,a,self.roll))
        t=s.copy();t[0]+=self.delta
        t[:,left]=ref[:,left]
        return t,s,step(q,a,a+self.recover),step(q,a,self.end)

    def target(self,q):
        t,s,v,w=self.shifts(q)
        J=self.labels(q)
        p,l,pl,ll=self.old.first(q);ko=self.old.fields(q)[5]
        po=np.stack((p,p*pl,p*pl*ll-ko*p*l*l))
        def pre(f):
            P,V,C,_=self.clock.data(self.L*f[0])
            return np.stack((P,self.L*V*f[1],self.L**2*C*f[1]**2+self.L*V*f[2]))
        pb=pre(t);pa=pre(s)
        P=mix(pb+prod(v,po-pa),po,w)
        lateral=(1-v[0])*(1-w[0]);lat1=-v[1]*(1-w[0])-(1-v[0])*w[1]
        # Before qa use the physical speed of the original hard arclength coordinate Q.
        L=self.L
        la=l+lateral*(L-l)
        dla=l*ll*(1-lateral)+lat1*(L-l)
        left=q<=self.qa
        la[left]=L*J[1,left];dla[left]=L*J[2,left]
        Q=J[0]
        K=-(P[2]-P[1]*dla/la)/(P[0]*la**2)
        if np.any((P[0]<=0)|(la<=0)|(J[1]<=0)):raise ArithmeticError('Degenerate new rotational metric')
        return Q,P[0],la/J[1],P[1]/(P[0]*J[1]),(dla/la-J[2]/J[1])/J[1],K

    def field(self,parent,q,u,donor,tail):
        near=q<self.end
        result=parent.copy()
        if not np.any(near):return result,self.labels(q)
        z=q[near];a=u[near];qb,qa,v,w=self.shifts(z)
        def get(h):
            W=np.empty((6,len(h[0]),3));inner=h[0]<=donor.history[-1]
            if inner.any():W[:,inner]=donor.evaluate(h[0,inner],a[inner])
            if (~inner).any():W[:,~inner]=tail.evaluate(h[0,~inner],a[~inner])
            T=W[1].copy();W[1]*=h[1,:,None];W[4]*=h[1,:,None]
            W[3]=W[3]*h[1,:,None]**2+T*h[2,:,None]
            return W
        b=get(qb);old=get(qa);part=parent[:,near]
        # Only the actual free-field discrepancy against the shorter guide is returned.
        # All its two radial jets have zero weight at the join.
        x=spatial_mix(b,b+part-old,v)
        result[:,near]=spatial_mix(x,part,w)
        return result,self.labels(q)

    def material(self,Z,LJ):
        f,fp,fpp=LJ;V=Z.copy()
        V[1]=Z[1]/fp[:,None];V[4]=Z[4]/fp[:,None]
        V[3]=(Z[3]-V[1]*fpp[:,None])/fp[:,None]**2
        return V


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator']
    t0=time.perf_counter_ns();r=op['tube_radius'];report=dict(trials=[],held=[])
    def emit(k,x):print('POLAR_MATERIAL_GUIDE_DIFFERENCE',k,json.dumps(x,allow_nan=False),flush=True)
    def save():
        report['inner_ns']=time.perf_counter_ns()-t0;p=out/'pending.json';p.write_text(json.dumps(report,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def write(name,**kwargs):
        p=out/name;np.savez_compressed(p,**kwargs)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    def verified(obj):
        p=src/obj['name']
        with p.open('rb') as f:
            if p.stat().st_size!=obj['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=obj['sha256']:raise ValueError(p)
        return p
    body,_,hard,donor,*_=ring.previous.reconstruct(src,op)
    with np.load(verified(op['complete_cauchy_extension'])) as f:
        tail=extension.diagonal.Collar.__new__(extension.diagonal.Collar)
        tail.history=f['x'];tail.raw=f['radial_position_velocity_acceleration'];tail.u=f['u']
        tail.rho=f['rho'];tail.rhot=f['rhot'];tail.source=f['initial_six'];tail.L=float(f['L']);tail.n=len(tail.u)
        clock=extension.HyperbolicClock(float(f['p_at_030']),float(f['v_at_030']),float(f['k']))
        if abs(tail.history[0]-donor.history[-1])>1e-12 or tail.L!=donor.L:raise ValueError('Mismatched true donors')
        tail.prepare()
    sites=[]
    for obj in op['last_surfaces']:
        with np.load(verified(obj)) as f:
            sites.append([f['material_six'],f['material_x_jet'],f['material_u_jet'],f['working_x'],f['working_u']])
    def evaluate(st,parameters,full=False):
        M=Transport(body.selected,clock,donor.L,parameters);Y,Q,U,wx,wu=st
        q,u=Q[0],U[0];res=[];jets=[]
        for k in range(0,len(q),430):
            sl=slice(k,k+430);w,J=M.field(Y[:,sl],q[sl],u[sl],donor,tail)
            res.append(M.material(w,J));jets.append(J)
        V=np.concatenate(res,axis=1);J=np.concatenate(jets,axis=1)
        s,P,lam,pl,ll,kref=M.target(q)
        framed=np.stack((V[1]/lam[:,None],V[2]/P[:,None]),axis=1)
        e=np.linalg.eigvalsh(framed@framed.transpose(0,2,1));k,N=ring.physical.curvature(V)
        if e.min()<=0:raise ArithmeticError('Nonimmersed material direction')
        norm=np.linalg.norm(V[0],axis=1);bend=np.max(abs(k),axis=1)
        h=np.sum(V[0,:,:2]*N[:,:2],axis=1)-r*np.sum(N[:,:2]**2,axis=1)
        hq,hu=np.meshgrid(np.linspace(donor.history[-1],(parameters[0]-.30)/donor.L,13),
                          2*np.pi*(np.arange(277)+.419)/277,indexing='ij')
        T=tail.evaluate(hq.ravel(),hu.ravel());TN=np.cross(T[2],T[1]);TN/=np.linalg.norm(TN,axis=1)[:,None]
        b=ring.contacts(V,N,(np.vstack((hard[0],T[0])),np.vstack((hard[1],TN))),r,75)
        gm=np.max(abs(e-1),axis=1);lk=np.argmax(bend);lg=np.argmax(gm)
        rec=dict(parameters=parameters,gram=float(gm.max()),log_error=float(abs(np.log(e)).max()),eigen=[float(e.min()),float(e.max())],
                 curvature=float(bend.max()),k_site=[float(s[lk]),float(u[lk])],g_site=[float(s[lg]),float(u[lg])],
                 radius=float(norm.max()),horizontal=float(h.min()),ball=[float(v['depth'][0]) for v in b],points=len(q),
                 K_range=[float(kref.min()),float(kref.max())],gauss_error=float(abs(k.prod(axis=1)-kref).max()),
                 actual_displacement=float(np.linalg.norm(V[0]-Y[0],axis=1).max()),regions={})
        for name,mask in [('hard',q<=M.qa),('returned',q>=M.end),('free',(q>M.qa)&(q<M.end))]:
            if mask.any():rec['regions'][name]=dict(gram=float(gm[mask].max()),curvature=float(bend[mask].max()),points=int(mask.sum()))
        if full:return rec,(J,V,N,k,e,h,P,lam,kref)
        return rec
    work=[]
    rng=np.random.default_rng(617914)
    for st in sites:
        q,u=st[1][0],st[2][0]
        ix=np.unique(np.r_[rng.choice(len(q),3900,False),np.flatnonzero((q>.09)&(q<.59)&(abs(np.sin(2*u))<.07))[::2],
                           np.flatnonzero(abs(q-.125)<1e-6)[::3]])
        work.append(ring.subset(st,ix))
    def score(v):
        return v['log_error']+1.48*max(0.,r*v['curvature']-1)+sum(max(0.,d)/r for d in v['ball'])+max(0.,v['radius']/r-5)
    for settings in op['guide_transports']:
        rep=[evaluate(st,settings) for st in work]
        rr=dict(parameters=settings,reads=rep,score=max(map(score,rep)))
        report['trials'].append(rr);emit('trial',rr);save()
    best=min(report['trials'],key=lambda a:a['score'])['parameters']
    M=Transport(body.selected,clock,donor.L,best)
    q=np.unique(np.r_[np.linspace(0,1,8193),M.qa,M.end,M.qa+M.recover,M.qa+M.roll])
    vals=M.target(q)
    report['definition']=write('complete-differenced-polar-shoulder-guide-and-its-physical-clock.npz',
        parameters=best,L=donor.L,original_material_q=q,material_q=vals[0],P=vals[1],lapse=vals[2],
        log_P_derivative=vals[3],log_lapse_derivative=vals[4],gauss=vals[5],
        original_clock=op['clock']['sha256'],old_worlds=[o['sha256'] for o in op['last_surfaces']],
        complete_extension=op['complete_cauchy_extension']['sha256'])
    for i,st in enumerate(sites):
        rec,(J,V,N,k,e,h,P,lam,kref)=evaluate(st,best,True)
        base_q,base_u=st[1:3]
        qmap=np.zeros_like(base_q);qmap[0]=J[0];qmap[1]=J[1];qmap[3]=J[2]
        Q=compose(qmap,base_q,base_u)
        W=np.stack([compose(V[:,:,n],Q,base_u) for n in range(3)],axis=2)
        rec['object']=write('complete-material-guide-extended-polar-world-'+str(i)+'.npz',material_six=V,working_six=W,
            material_x_jet=Q,material_u_jet=base_u,working_x=st[3],working_u=st[4],normal=N,curvatures=k,
            eigenvalues=e,horizontal=h,target_radius=P,target_lapse=lam,gauss=kref,definition=report['definition']['sha256'])
        report['held'].append(rec);emit('held',rec);save()
    emit('complete',dict(definition=report['definition'],elapsed=report['inner_ns']))

if __name__=='__main__':main()
