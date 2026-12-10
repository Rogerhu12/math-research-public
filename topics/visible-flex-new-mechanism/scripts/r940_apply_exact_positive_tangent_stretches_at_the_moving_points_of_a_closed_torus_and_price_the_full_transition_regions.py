"""Change the measured physical peaks by compact exact tangent prescriptions and reprice their whole transition regions."""
import hashlib
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx

import actual_compact_physical_gradient as previous
from actual_second_contact_full_envelope import foot
from affine_conformal_rows import Periods
from finite_cylindrical_world_cones import spectrum
from joint_period_physical_torus_step import points, unique_rows, distances, report
from physical_conormal_world import focal
from compact_positive_metric_jets import PositiveJet, prescribed
from selected_metric_jet_input import ID, ZIP

OUTPUT = 'actual_compact_exact_anchor_tangent_maps_of_the_returned_induced_torus.json'
# Three independently tested support widths and a local pressure gate, with finite step lengths.
OPTIONS = [(n,h,a,gate) for n,h,gate in ((1,.4,False),(3,.4,False),(3,.8,True))
           for a in (1.,.25,.0625,.015625)]


class Archive:
    def __init__(self,path):
        self.path=path
    def __truediv__(self,name):
        if name=='bound_complete_physical_parent.json':
            class Parent:
                def read_text(self):
                    return json.dumps({'run':previous.ID,'sha256':previous.ZIP})
            return Parent()
        return self.path/name
    def __fspath__(self):
        return str(self.path)
    def __getattr__(self,key):
        return getattr(self.path,key)


class Returned:
    def __init__(self,p):
        raw=json.loads((p/'bound_complete_physical_parent.json').read_text())
        if raw['run']!=ID or raw['sha256']!=ZIP or previous.KIND!='signed_profile':
            raise ArithmeticError('wrong signed-profile compact archive')
        self.A=previous.Source(Archive(p))
        r=json.loads((p/previous.OUTPUT).read_text());sel=r['selected']
        if sel is None or r['parent']!=previous.ID or r['previous_world']!=self.A.world:
            raise ArithmeticError('different retained compact torus')
        with np.load(p/previous.PARAMETERS) as z:
            if int(z['selected'])!=sel or int(z['denominator'])!=previous.DEN:
                raise ArithmeticError('different compact coefficient bank')
            self.clock=z['clock'].copy();self.ticks=z['ticks'][[sel]].copy()
        self.world=r['world'];self.D=float(self.A.D);self.r=float(self.A.r);self.ref=self.A.ref
        identity=hashlib.sha256(self.A.world.encode()+self.A.anchors.tobytes()+np.float64(self.A.radius).tobytes()+
                                self.clock.tobytes()+self.ticks[0].tobytes()).hexdigest() if sel else self.A.world
        if identity!=self.world or self.ref.sha!=r['target']:
            raise ArithmeticError('wrong material target or motion')
        j=r['independent_indices'].index(sel);where=np.asarray(r['witnesses'][j])
        # First anchor is the larger signed eigenvalue error in the retained full comparison.
        ind=np.argsort(r['independent'][j][:2])[::-1]
        order=[*ind.tolist(),2];self.labels=np.array([where[i,1:] for i in order])
        fallback=list(self.A.anchors)+list(points((25,29)))
        kept=[]
        for row in [*self.labels,*fallback]:
            if all(np.linalg.norm(np.mod(row-q+.5,1.)-.5)>1e-8 for q in kept):
                kept.append(row)
                if len(kept)==3:break
        self.labels=np.asarray(kept);self.witness_t=where[:,0]
        self.marks=list(map(arb,r['terminal_signed']));self.image=arb(r['image']).lower()
        if self.image<=0 or min(self.marks)<=arb('.3'):
            raise ArithmeticError('source lacks the certified endpoint witnesses')
        self.d0=r['initial_D'];self.H=self.ref.at(self.labels)
        # The exact radii use the actual centers and the same original finite material signed witnesses.
        self.protected=self.A.original.raw.a.mark_points
        qend=np.vstack((self.labels,self.protected));end=self.frame(1.,qend,True)[0]
        self.end_dist=[]
        for j,x in enumerate(end[:3]):
            different=np.linalg.norm(np.mod(self.protected-self.labels[j]+.5,1.)-.5,axis=1)>0.
            self.end_dist.append(float(np.linalg.norm(end[3:][different]-x,axis=1).min()) if different.any() else np.inf)
        self.end_jet=self.base_jets(1.)

    def frame(self,t,q,registered):
        raw=self.A.frame(t,q,registered)
        controls=previous.interpolation(t,self.clock,self.ticks)[0]
        return previous.local.transform(*raw,self.A.centers(t),self.A.radius,controls) if np.any(controls) else raw

    def base_jets(self,t):
        X,T,n,N=self.frame(t,self.labels,True)
        E=spectrum(T,self.H)[0].max(1);blocks=[];eta=[]
        for a,b,c,h in zip(T,n,N,self.H):
            L,d=prescribed(a,b,c,h,self.r,.004*t)
            blocks.append(np.eye(3) if t==0. else L);eta.append(d)
        if t==0. and E.max()>2e-8:
            raise ArithmeticError(('the actual initial Gram is different',E))
        return X,np.array(blocks),E,np.asarray(eta)

    def maps(self,t,data,option):
        n,width,gain,gate=option;X,L,E,_=data
        Y,Le,Ee,_=self.end_jet
        out=[];limits=[]
        for j in range(n):
            def amplitude(x):
                return gain*(np.clip((x-.5)/.3,0.,1.) if gate else 1.)
            full=np.linalg.eigvalsh(Le[j])**amplitude(Ee[j])
            delta=np.max(abs(full-1.))
            end_radius=min(width*self.D,.48*self.end_dist[j],float(self.image)/(4*max(1e-14,delta)))
            radius=(1.-t**8)*width*self.D+t**8*end_radius
            if n>1:
                radius=min(radius,.48*min(np.linalg.norm(X[j]-X[k]) for k in range(n) if k!=j))
            # At a coincident center the C^2 norm of the shrinking perturbation tends to zero.
            real_gain=amplitude(E[j])*min(1.,(radius/(.008*self.D))**3)
            if radius>0 and real_gain>0:
                out.append(PositiveJet(X[j],radius,L[j],real_gain))
            limits.append((radius,real_gain))
        return out,limits


def apply(raw,maps):
    for disk in maps:raw=disk.apply(*raw)
    return raw


def check(A):
    audits=[]
    for t in (0.,.133,.511,.913,1.):
        data=A.base_jets(t);raw=A.frame(t,A.labels,True)
        center=data[0][0];L=data[1][0]
        jet=PositiveJet(center, .31*A.D,L)
        y,T,n,N=jet.apply(*[m[:1] for m in raw])
        oldb=-raw[1][0]@raw[3][0].T;G=T[0]@T[0].T
        b=-T[0]@N[0].T
        f=float(np.linalg.norm(G-A.H[0])/np.linalg.norm(A.H[0]))
        s=float(np.linalg.norm(b-data[3][0]*oldb)/(1+np.linalg.norm(oldb)))
        x=center+np.array([[.1,.4,.7]])*jet.radius
        v=np.broadcast_to(np.array([[[.17,-.29,.41],[-.21,.37,.09]]]),(1,2,3))
        _,J,dJ=jet.jets(x,v)
        dh=2**-17;der=[]
        for j in range(2):
            yp,jp,_=jet.jets(x+dh*v[:,j],v)
            ym,jm,_=jet.jets(x-dh*v[:,j],v)
            der.extend([abs((yp-ym)/(2*dh)-v[:,j:j+1]@J).max(),abs((jp-jm)/(2*dh)-dJ[:,j]).max()])
        error=max(der)
        if max(f,s)>2e-8 or error>1e-6:
            raise ArithmeticError(('physical center or transition derivative mismatch',t,f,s,error))
        audits.append([t,f,s,error])
    return audits


def assess(A,times,q,options,kind,shape=None):
    values=np.zeros((len(options),5));sites=np.zeros((len(options),3,3));intr=[]
    H=A.ref.at(q);target=A.ref.period(shape) if shape else None
    for t in times:
        data=A.base_jets(t);raw=A.frame(t,q,kind=='metric');row=[]
        for j,opt in enumerate(options):
            jets,_=A.maps(t,data,opt) if opt else ([],[])
            F,T,n,N=apply(raw,jets)
            if shape:
                ph=Periods(T.reshape(*shape,2,3));row.append([distances(ph.H[None],target)[0],ph.density.mean()])
                continue
            E=spectrum(T,H)[0];ke,ind=focal(T,N,limit=1)
            idx=np.r_[E.argmax(0),ind[0]];v=np.r_[E[idx[:2],np.arange(2)],A.r*np.sqrt(ke[0])]
            for k in range(3):
                if v[k]>values[j,k]:values[j,k]=v[k];sites[j,k]=[t,*q[idx[k]]]
            if kind=='feet':values[j,3:]=np.maximum(values[j,3:],foot(F,n,A.r))
        if shape:intr.append(row)
    if shape:
        m=np.asarray(intr)
        return np.stack((m[:,:,0].max(0),abs(np.log(m[:,:,1]/m[0,0,1])).max(0)),axis=1)
    return values,sites


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    A=Returned(p);audit=check(A);opt=[None,*OPTIONS]
    ts=np.unique(np.r_[A.clock,A.A.ts[::6],A.witness_t,(np.arange(53)+.337)/53])
    workq=unique_rows(np.vstack((A.labels,A.A.qh[::7],points((39,43),.313))))
    work,w=assess(A,ts,workq,opt,'metric')
    ht=np.unique(np.r_[ts,A.A.ts,(np.arange(97)+.413)/97])
    q=unique_rows(np.vstack((A.labels,A.A.qh,workq,w.reshape(-1,3)[:,1:],points((51,59),.563))))
    base,bs=assess(A,ht,q,[None],'metric')
    good=[i for i in range(1,len(opt)) if work[i,:2].max()<base[0,:2].max() and work[i,2]<1.]
    held,ws=assess(A,ht,q,[opt[i] for i in good],'metric') if good else (np.empty((0,5)),np.empty((0,3,3)))
    test=[0,*good];held=np.vstack((base,held));sites=np.concatenate((bs,ws))
    feasible=[i for j,i in enumerate(test) if not i or (held[j,2]<1 and held[j,:2].max()<base[0,:2].max())]
    gq=unique_rows(np.vstack((sites.reshape(-1,3)[:,1:],A.labels,A.A.g['BG'].x[::4],points((47,51),.817))))
    geometry,_=assess(A,ht,gq,[opt[i] for i in feasible],'feet')
    valid=[i for j,i in enumerate(feasible) if max(geometry[j,2:])<1]
    sel=min(valid,key=lambda i:held[test.index(i),:2].max()) if valid else 0
    ii=list(dict.fromkeys([0,sel]));shape=(43,47)
    ins=assess(A,ts,points(shape),[opt[i] for i in ii],'integrals',shape)
    image=A.image if not sel else (3*A.image/4).lower()
    data=dict(parent=ID,parent_world=A.world,target=A.ref.sha,labels=A.labels.tolist(),options=opt,selection=sel,
              initial_D=A.d0,signed=list(map(str,A.marks)),image=str(image),grid=[len(ht),len(q),len(gq)],
              center_and_transition_jet_audits=audit,working=work.tolist(),independent_indices=test,
              independent=held.tolist(),sites=sites.tolist(),feet_indices=feasible,geometry=geometry.tolist(),
              integral_indices=ii,period_and_log_area=ins.tolist(),end_distances=A.end_dist)
    report(o,OUTPUT,data)
    print('true compact positive center jets',dict(selection=sel,grid=data['grid'],baseline=base[0].tolist(),
          chosen=held[test.index(sel)].tolist(),working=work.tolist(),geometry=geometry.tolist(),
          integrals=ins.tolist(),audit=audit,initial_D=A.d0,signed=data['signed'],image=str(image)),flush=True)


if __name__=='__main__':
    main()
