"""Fit actual compact world deformations to one returned full tensor and its physical spectrum."""
import hashlib,json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb,ctx
from actual_second_contact_full_envelope import foot
import compact_affine_moments as local
from fit_compact_physical_fields import Fit
from finite_compact_world_cones import Finite
from selected_compact_affine_input import ID,ZIP,KIND
if KIND in ('signed_profile','affine'):
    import actual_affine_world_after_parallel_windows as previous
from affine_conformal_rows import Periods
from finite_cylindrical_world_cones import spectrum
from physical_conormal_world import focal
from joint_period_physical_torus_step import points,unique_rows,report

DEN=2**40
POWER=((1,2),(-1,2),(1,3))
OUTPUT='compact_world_tensor_and_signed_curvature_controls_of_the_actual_returned_torus.json'
PARAMETERS='the_actual_compact_world_affine_torus_control_tensors_and_material_centers.npz'


class Source:
    def __init__(self,p):
        b=json.loads((p/'bound_complete_physical_parent.json').read_text())
        if b['run']!=ID or b['sha256']!=ZIP:raise ArithmeticError('wrong physical input archive')
        if KIND=='signed_profile':
            if ID!=previous.ID or ZIP!=previous.ZIP:raise ArithmeticError('affine and compact controls have different input profiles')
            rec=json.loads((p/previous.INPUT).read_text());chosen=rec['selected']
            A=previous.Current(p);self.clock=A.clock.copy()
            self.bank=np.zeros((1,len(self.clock),6),dtype=np.int64);self.world=A.world
            self.mark=[arb(x).lower() for x in A.mark];self.image=arb(A.image).lower()
            self.peaks=np.array(rec['source_witness'])
        elif KIND=='affine':
            rec=json.loads((p/previous.OUTPUT).read_text())
            if rec['parent']!=previous.ID:raise ArithmeticError('different underlying signed parallel profile')
            class ParentFiles:
                def __truediv__(self,key):
                    if key=='bound_complete_physical_parent.json':
                        return SimpleNamespace(read_text=lambda:json.dumps({'run':previous.ID,'sha256':previous.ZIP}))
                    return p/key
                def __fspath__(self):return str(p)
                def __getattr__(self,key):return getattr(p,key)
            A=previous.Current(ParentFiles())
            if A.world!=rec['input_world'] or A.ref.sha!=rec['target']:raise ArithmeticError('changed underlying tensor')
            chosen=rec['selected']
            with np.load(p/'the_full_endpoint_fixed_affine_torus_world_controls.npz') as z:
                if int(z['selected'])!=chosen or int(z['denominator'])!=previous.DEN:raise ArithmeticError('bad affine controls')
                self.clock=z['clock'].copy();self.bank=z['ticks'][[chosen]].copy()
            self.world=hashlib.sha256(A.world.encode()+self.clock.tobytes()+self.bank[0].tobytes()).hexdigest() if chosen else A.world
            if self.world!=rec['world']:raise ArithmeticError('different affine world')
            self.mark=[arb(x).lower() for x in rec['signed']];self.image=arb(rec['image']).lower()
            self.peaks=np.array(rec['witnesses'][chosen])
        else:raise ValueError('unknown source field')
        self.original=A;self.ref=A.ref;self.D=A.D;self.Dlo=A.raw.Dlo;self.r=A.r;self.ts=A.ts;self.qh=A.qh;self.g=A.g
        self.anchors=np.vstack((self.peaks[:,1:],[[.13,.21],[.39,.73],[.71,.34],[.84,.89]]))
        self.radius=float(self.D)*.32

    def frame(self,t,q,material=False):
        raw=self.original.frame(t,q,material)
        return raw if KIND=='signed_profile' else previous.transform(*raw,previous.values(t,self.clock,self.bank)[0])

    def centers(self,t):
        return self.frame(t,self.anchors,True)[0]


def interpolation(t,clock,bank):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2)
    u=(t-clock[j])/(clock[j+1]-clock[j])
    return ((1-u)*bank[:,j]+u*bank[:,j+1])/DEN


def endpoint(A,controls):
    # |eta*x| <= R*(8/9)^4/3. Gershgorin yields an outward matrix norm bound for each real support.
    error=arb(0)
    for v in controls:
        a,b,c,h,k,l=[arb(int(x))/DEN for x in v]
        error+=max((abs(a)+abs(h)+abs(k)).upper(),(abs(b)+abs(h)+abs(l)).upper(),(abs(c)+abs(k)+abs(l)).upper())
    err=(error*arb(A.radius)*(arb(8)/9)**4/3).upper()
    # The reference diameter has a separate directed lower bound for this fixed initial material world.
    dlow=A.Dlo
    if dlow is None:raise ArithmeticError('initial diameter lower bound required')
    return [(w-err/dlow).lower() for w in A.mark],(A.image-err).lower()


def responses(raw,centers,radius,shape,probes,derivative=True):
    F,T,n,N=raw;ph=Periods(T.reshape(*shape,2,3))
    if derivative:return local.Responses(*raw,centers,radius).intrinsic(ph,probes,POWER)
    g=T@T.swapaxes(1,2);ar=np.sqrt(np.linalg.det(g));K=np.linalg.det(-T@N.swapaxes(1,2))/ar**2
    return np.r_[np.diag(probes.T@ph.H@probes),ar.mean(),[(ar*np.maximum(s*K,0.)**m).mean() for s,m in POWER]]


def build(A,clock):
    q=unique_rows(np.vstack((points((29,33),.319),A.qh[::14],A.peaks[:,1:])))
    shape=(29,33);qh=points(shape);H=A.ref.at(q)
    W=np.linalg.inv(np.linalg.cholesky(A.ref.period(shape))).T
    probes=np.column_stack((W[:,0],(W[:,0]+W[:,1])/np.sqrt(2)))
    target=responses(A.frame(0.,qh),A.centers(0.),A.radius,shape,probes,False)
    m=len(A.anchors);bank=np.zeros((7,len(clock),m,6),dtype=np.int64);stats=[];audits=[]
    for j,t in enumerate(clock):
        if not j:continue
        centers=A.centers(t);hraw=A.frame(t,qh);raw=A.frame(t,q,True)
        v,J=responses(hraw,centers,A.radius,shape,probes)
        if len(audits)<3 and (not audits or t>.9 or (len(audits)==1 and t>.45)):
            direction=np.random.default_rng(9122026+j).normal(size=(m,6));direction*=.13/np.max(abs(direction))
            step=2**-16
            sides=[responses(local.transform(*hraw,centers,A.radius,sign*step*direction),centers,A.radius,shape,probes,False) for sign in (-1,1)]
            err=float(np.max(abs((np.log(sides[1])-np.log(sides[0]))/(2*step)-J@direction.ravel())))
            if err>2e-6:raise ArithmeticError(('incorrect compact physical derivative',t,err))
            audits.append([t,err])
        model=Fit(raw,H,A.r,centers,A.radius);ls=[]
        for k,(trust,guard,mix) in enumerate(((.005,.9996,0.),(.011,.9993,1.5),(.017,.9992,3.)),start=1):
            active=Finite(raw,H,A.r,centers,A.radius) if k==3 else model
            inherited=max(float(vv.max()) for vv,_ in model.rows)
            guard=min(1.-1e-8,max(guard,inherited+1e-9))
            cp,stat=active.solve(trust,guard,np.log(v/target),J,mix)
            ticks=np.rint(cp*DEN).astype(np.int64)
            if t<1.:bank[k,j]=ticks
            else:
                for depth in range(25):
                    vv=np.rint(ticks/(2**depth)).astype(np.int64)
                    marks,image=endpoint(A,vv)
                    if min(marks)>arb('.3') and image>0:ticks=vv;break
                else:ticks=np.zeros_like(ticks)
            bank[k+3,j]=ticks;ls.append(stat)
        stats.append([float(t),float(np.linalg.svd(J,compute_uv=False)[-1]),ls])
    return bank,audits,stats


def price(A,clock,bank,times,q,ids,feet=False,shape=None):
    H=A.ref.at(q);out=np.zeros((len(ids),5));where=np.zeros((len(ids),3,3));measure=[]
    if shape is not None:
        W=np.linalg.inv(np.linalg.cholesky(A.ref.period(shape))).T
        probes=np.column_stack((W[:,0],(W[:,0]+W[:,1])/np.sqrt(2)))
    for t in times:
        raw=A.frame(t,q,not feet and shape is None);centers=A.centers(t);p=interpolation(t,clock,bank);mom=[]
        for j,i in enumerate(ids):
            r=local.transform(*raw,centers,A.radius,p[i]) if np.any(p[i]) else raw
            F,T,n,N=r
            if shape is not None:
                mom.append(responses(r,centers,A.radius,shape,probes,False));continue
            ev=spectrum(T,H)[0];ke,ix=focal(T,N,limit=1);jj=np.r_[ev.argmax(0),ix[0]]
            v=np.r_[ev[jj[:2],np.arange(2)],A.r*np.sqrt(ke[0])]
            for k in range(3):
                if v[k]>out[j,k]:out[j,k]=v[k];where[j,k]=[t,*q[jj[k]]]
            if feet:out[j,3:]=np.maximum(out[j,3:],foot(F,n,A.r))
        if shape is not None:measure.append(mom)
    if shape is not None:
        arr=np.asarray(measure)
        return np.max(abs(np.log(arr/arr[0,0])),axis=0)
    return out,where


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    A=Source(p)
    clock=np.unique(np.r_[A.clock[::2],A.ts[::10],A.peaks[:,0],0.,1.])
    raw,audit,models=build(A,clock)
    bank=np.concatenate((raw,np.rint(raw[1:]*.5).astype(np.int64),np.rint(raw[1:]*.25).astype(np.int64)))
    _,inds=np.unique(bank.reshape(len(bank),-1),axis=0,return_index=True)
    bank=bank[np.sort(inds)]
    bound=float(3*abs(bank).max(axis=-1).sum(axis=-1).max()/DEN)
    if bound>=1.:raise ArithmeticError('compact maps lost their global derivative margin')
    ids=list(range(len(bank)))
    q=unique_rows(np.vstack((points((41,47),.339),A.qh[::8],A.peaks[:,1:])))
    wt=np.unique(np.r_[clock,A.ts[::4],(np.arange(57)+.563)/57])
    worked,sites=price(A,clock,bank,wt,q,ids)
    tt=np.unique(np.r_[wt,A.ts,(np.arange(97)+.353)/97,getattr(A,'required_times',[])])
    hq=unique_rows(np.vstack((q,A.qh,points((53,59),.613),A.peaks[:,1:],sites.reshape(-1,3)[:,1:],getattr(A,'required_material',np.empty((0,2))))))
    baseline,bw=price(A,clock,bank,tt,hq,[0])
    # Every working point belongs to the independent union. A single measured excess over this
    # union's baseline already excludes global improvement. A relative rise on the working subset does not.
    budget=getattr(A,'peak_budget',baseline[0,:2].max())
    others=[i for i in ids if i and worked[i,:2].max()<budget+1e-7]
    tested=[0,*others]
    if others:
        trial,tw=price(A,clock,bank,tt,hq,others)
        held=np.concatenate((baseline,trial));hw=np.concatenate((bw,tw))
    else:held,hw=baseline,bw
    gq=unique_rows(np.vstack((points((45,51),.771),A.g['BG'].x[::5],hw.reshape(-1,3)[:,1:])))
    feasible=[i for j,i in enumerate(tested) if not i or (held[j,2]<1 and held[j,:2].max()<budget)]
    contact,_=price(A,clock,bank,tt,gq,feasible,feet=True)
    marks=[endpoint(A,v[-1]) for v in bank]
    good=[i for j,i in enumerate(feasible) if i and max(contact[j,2:])<1 and min(marks[i][0])>arb('.3') and marks[i][1]>0]
    sel=min(good,key=lambda i:held[tested.index(i),:2].max()) if good else 0
    harmonic_ids=sorted(set((0,sel)).union(feasible))
    hshape=(43,47)
    values=price(A,clock,bank,np.unique(np.r_[clock,A.ts[::4]]),points(hshape),harmonic_ids,shape=hshape)
    world=hashlib.sha256(A.world.encode()+A.anchors.tobytes()+np.float64(A.radius).tobytes()+clock.tobytes()+bank[sel].tobytes()).hexdigest()
    if not sel:world=getattr(A,'incumbent',A.world)
    data=dict(parent=ID,previous_world=A.world,world=world,target=A.ref.sha,selected=sel if (sel or not getattr(A,'phase_one',False)) else None,seed_focal_witness=getattr(A,'seed_witness',None),retained_input=getattr(A,'incumbent',A.world),grid=[len(tt),len(hq),len(gq)],
        inherited_endpoint_witnesses=getattr(A,'original_endpoint_witnesses',None),initial_D=str(A.D),initial_diameter_lower=str(A.Dlo),diameter_lower_pair=getattr(A,'lower_labels',None),terminal_signed=[str(x) for x in marks[sel][0]],image=str(marks[sel][1]),
        globally_invertible_derivative_norm_upper=bound,models=models,actual_derivative_audits=audit,working=worked.tolist(),
        independent_indices=tested,independent=held.tolist(),witnesses=hw.tolist(),geometric_indices=feasible,
        geometry=contact.tolist(),integral_indices=harmonic_ids,integral_log_errors=values.tolist())
    if data['selected'] is None:
        data['terminal_signed']=A.incumbent_marks;data['image']=A.incumbent_image
    report(o,OUTPUT,data)
    np.savez_compressed(o/PARAMETERS,clock=clock,ticks=bank,denominator=DEN,anchors=A.anchors,radius=A.radius,selected=sel if data['selected'] is not None else -1)
    j=tested.index(sel);i=feasible.index(sel)
    print('compact physical tensor result',{'selected':data['selected'],'world':world,'target':A.ref.sha,'grid':data['grid'],
        'seed_world':A.world,'seed_independent':held[0].tolist(),'seed_geometry':contact[0].tolist(),
        'selected_independent':None if data['selected'] is None else held[j].tolist(),
        'selected_geometry':None if data['selected'] is None else contact[i].tolist(),
        'evaluated_integrals':values[harmonic_ids.index(sel)].tolist(),
        'terminal_signed':data['terminal_signed'],'image':data['image'],'response':audit},flush=True)


if __name__=='__main__':main()
