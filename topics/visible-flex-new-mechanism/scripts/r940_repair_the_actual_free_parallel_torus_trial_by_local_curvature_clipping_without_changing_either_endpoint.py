"""Repair the remaining physical focal overrun without changing either endpoint or the registered target."""
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb,ctx
from affine_conformal_rows import Periods
from finite_cylindrical_world_cones import spectrum
from physical_conormal_world import focal
from actual_second_contact_full_envelope import foot
from joint_period_physical_torus_step import points,unique_rows,distances,report
import compact_focal_continuation as previous
from true_quadratic_curvature_clipping import apply,compact_controls
from selected_curvature_clip_input import ID,ZIP

OUTPUT='endpoint_fixed_physical_curvature_repairs_of_the_actual_returned_compact_torus.json'
OPTIONS=[(m,width,goal,gain) for m,width in ((1,.24),(5,.20),(8,.34))
         for goal,gain in ((.994,1.),(.98,1.),(.955,1.),(.98,.5))]


class Source:
    def __init__(self,p):
        b=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/'second_compact_phase_receipt.json').read_text())
        if b['run']!=ID or b['sha256']!=ZIP or rec['parent']!=previous.ID:
            raise ArithmeticError('different continued physical field')
        class Archive:
            def __truediv__(self,key):
                if key=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':previous.ID,'sha256':previous.ZIP}))
                return p/key
            def __fspath__(self):return str(p)
            def __getattr__(self,key):return getattr(p,key)
        previous.original_endpoint=previous.oldsolver.endpoint
        A=previous.Current(Archive());self.A=A
        if A.world!=rec['previous_world'] or A.ref.sha!=rec['target']:
            raise ArithmeticError('different registered tensor or intermediate field')
        with np.load(p/'second_compact_phase_parameters.npz') as z:
            bank=z['ticks'];self.clock=z['clock'].copy()
            if not np.array_equal(z['anchors'],A.anchors) or z['radius']!=A.radius:
                raise ArithmeticError('different physical support')
            if int(z['selected'])!=(-1 if rec['selected'] is None else rec['selected']):
                raise ArithmeticError('changed actual retention')
        test=rec['independent_indices'];held=np.asarray(rec['independent'])
        self.phase=rec['selected'] is None;self.incumbent=rec['world']
        self.incmarks=rec['terminal_signed'];self.incimage=rec['image']
        if self.phase:
            choice=[]
            for j,i in enumerate(test):
                if held[j,2]>=held[0,2] or held[j,:2].max()>=A.peak_budget:continue
                m,im=previous.endpoint(A,bank[i,-1])
                if min(m)>arb('.3') and im>0:choice.append((held[j,2],i))
            ix=min(choice)[1] if choice else 0
        else:ix=int(rec['selected'])
        self.bank=bank[[ix]].copy()
        self.world=hashlib.sha256(A.world.encode()+A.anchors.tobytes()+np.float64(A.radius).tobytes()+self.clock.tobytes()+bank[ix].tobytes()).hexdigest() if ix else A.world
        if not self.phase and self.world!=self.incumbent:raise ArithmeticError('wrong accepted physical coefficients')
        self.stored=ix;self.mark,self.image=previous.endpoint(A,bank[ix,-1])
        self.budget=A.peak_budget if self.phase else float(held[test.index(ix),:2].max())
        self.D=A.D;self.r=A.r;self.ref=A.ref
        self.times=np.unique(np.r_[self.clock,A.required_times,A.ts])
        proposal=np.asarray(rec['witnesses'])[:,:,1:]
        seed=np.asarray(rec['witnesses'][test.index(ix)])[2]
        self.hot_t=seed[0]
        sources=[seed[1:],*proposal[:,2,:],A.base.peaks[2,1:],*A.anchors,*A.base.anchors]
        labels=[]
        for q in sources:
            if all(np.linalg.norm((q-x+.5)%1.-.5)>.018 for x in labels):
                labels.append(q)
        self.anchors=np.asarray(labels[:8])
        if not len(self.anchors):raise ArithmeticError('no actual focal material location')

    def frame(self,t,q,registered):
        raw=self.A.frame(t,q,registered)
        C=previous.oldsolver.interpolation(t,self.clock,self.bank)[0]
        if np.any(C):
            return previous.oldsolver.local.transform(*raw,self.A.centers(t),self.A.radius,C)
        return raw

    def slices(self,t):
        return self.frame(t,self.anchors,True)

    def changed(self,t,raw,S,option):
        if option is None:return raw,0.
        count,width,goal,gain=option
        k=min(count,len(self.anchors));X,T,n,N=[a[:k] for a in S]
        radius=width*float(self.D)
        if k>1:
            pair=np.linalg.norm(X[:,None,:]-X[None,:,:],axis=2)
            np.fill_diagonal(pair,np.inf)
            # Distinct supports may overlap, but no other traced center receives a second jet there.
            radius=min(radius,.88*float(pair.min()))
        if radius<=1e-10:return raw,0.
        C,bound,_=compact_controls(t,T,n,N,self.r,radius,goal,gain)
        # Continuous C2 extension if two tracked centers coalesce.
        gate=min(1.,(radius/(.008*float(self.D)))**2)
        C*=gate
        return (apply(*raw,X,n,C,radius) if np.any(C) else raw),bound*gate


def price(A,times,q,opts,kind,shape=None):
    target=A.ref.at(q);out=np.zeros((len(opts),5));at=np.zeros((len(opts),3,3));bound=np.zeros(len(opts));m=[]
    href=A.ref.period(shape) if shape else None
    for t in times:
        raw=A.frame(t,q,kind=='metric');S=A.slices(t);row=[]
        for j,opt in enumerate(opts):
            (F,T,n,N),b=A.changed(t,raw,S,opt);bound[j]=max(bound[j],b)
            if shape:
                P=Periods(T.reshape(*shape,2,3));row.append([distances(P.H[None],href)[0],P.density.mean()]);continue
            G=spectrum(T,target)[0];cur,idx=focal(T,N,limit=1);ii=np.r_[G.argmax(0),idx[0]]
            v=np.r_[G[ii[:2],np.arange(2)],A.r*np.sqrt(cur[0])]
            for a in range(3):
                if v[a]>out[j,a]:out[j,a]=v[a];at[j,a]=[t,*q[ii[a]]]
            if kind=='feet':out[j,3:]=np.maximum(out[j,3:],foot(F,n,A.r))
        if shape:m.append(row)
    if shape:
        x=np.asarray(m)
        return np.stack((x[:,:,0].max(0),abs(np.log(x[:,:,1]/x[0,0,1])).max(0)),axis=1)
    return out,at,bound


def check(A):
    records=[];opt=(1,.24,.98,1.)
    for t in np.unique([.23,A.hot_t,.78]):
        S=A.slices(t)
        q=A.anchors[:1]
        raw=A.frame(t,q,True);new,bound=A.changed(t,raw,S,opt)
        fc0=A.r*np.sqrt(focal(raw[1],raw[3],limit=1)[0][0])
        fc=A.r*np.sqrt(focal(new[1],new[3],limit=1)[0][0])
        e=np.max(abs(new[1]-raw[1]))
        if e>2e-9 or (0.1<t<.9 and bound<.79 and abs(fc-min(fc0,.98))>2e-7):
            raise ArithmeticError(('prescribed actual root curvature',t,fc0,fc,bound,e))
        site=(q+np.array([[.012,-.009]]))%1.;out=A.changed(t,A.frame(t,site,True),S,opt)[0]
        eps=2**-18;errors=[]
        for j in range(2):
            h=eps*np.eye(2)[j];a=[]
            for sign in (-1,1):
                a.append(A.changed(t,A.frame(t,(site+sign*h)%1.,True),S,opt)[0])
            errors.extend([float(np.max(abs((a[1][k]-a[0][k])/(2*eps)-out[k+1][:,j]))) for k in (0,2)])
        if max(errors)>3e-3:raise ArithmeticError(('wrong actual transition jet',t,errors))
        records.append([float(t),float(fc0),float(fc),float(e),errors])
    return records


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Source(p)
    audit=check(A);opt=[None,*OPTIONS]
    wt=np.unique(np.r_[A.clock,A.A.ts[::5],A.hot_t,(np.arange(67)+.643)/67])
    wq=unique_rows(np.vstack((A.anchors,A.A.required_material[::9],points((43,47),.419))))
    wo,wa,_=price(A,wt,wq,opt,'metric')
    ht=np.unique(np.r_[A.times,wt,(np.arange(97)+.393)/97])
    q=unique_rows(np.vstack((wq,A.A.required_material,A.A.qh,wa.reshape(-1,3)[:,1:],points((53,59),.697))))
    hb,at,bb=price(A,ht,q,[None],'metric')
    budget=A.budget if A.phase else hb[0,:2].max()
    ids=[i for i in range(1,len(opt)) if wo[i,2]<1 and wo[i,:2].max()<budget]
    val,sites,bo=price(A,ht,q,[opt[i] for i in ids],'metric') if ids else (np.empty((0,5)),np.empty((0,3,3)),np.empty(0))
    test=[0,*ids];held=np.vstack((hb,val));where=np.concatenate((at,sites))
    feas=[i for j,i in enumerate(test) if not i or (held[j,:2].max()<budget and held[j,2]<1)]
    gq=unique_rows(np.vstack((A.anchors,where.reshape(-1,3)[:,1:],A.A.g['BG'].x[::4],points((43,51),.733))))
    feet,_,_=price(A,ht,gq,[opt[i] for i in feas],'feet')
    good=[i for j,i in enumerate(feas) if i and max(feet[j,2:])<1 and min(A.mark)>arb('.3') and A.image>0]
    chosen=min(good,key=lambda i:held[test.index(i),:2].max()) if good else (None if A.phase else 0)
    i=chosen if chosen is not None else 0;used=list(dict.fromkeys([0,i]));hshape=(43,47)
    inv=price(A,wt,points(hshape),[opt[j] for j in used],'invariants',hshape)
    data=dict(parent=ID,actual_input=A.world,retained_input=A.incumbent,retained_compact_index=A.stored,target=A.ref.sha,selection=chosen,
              grid=[len(ht),len(q),len(gq)],anchors=A.anchors.tolist(),options=opt,fixed_tensor_budget=budget,working=wo.tolist(),
              independent_indices=test,independent=held.tolist(),witnesses=where.tolist(),geometry_indices=feas,geometry=feet.tolist(),
              physical_Lipschitz_bound=np.r_[bb,bo].tolist(),endpoint_unchanged=True,initial_D=str(A.D),
              signed=list(map(str,A.mark)) if chosen is not None else A.incmarks,image=str(A.image) if chosen is not None else A.incimage,
              integral_indices=used,period_and_area=inv.tolist(),curvature_and_derivative_audits=audit)
    report(o,OUTPUT,data)
    print('true compact second jet curvature repair',dict(selection=chosen,base=hb[0].tolist(),returned=held[test.index(i)].tolist(),
          geometry=feet.tolist(),work=wo.tolist(),budget=budget,integrals=inv.tolist(),signed=data['signed'],image=data['image'],audit=audit),flush=True)


if __name__=='__main__':main()
