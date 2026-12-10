"""Fit all three independent ambient coordinates on a returned compact physical torus."""
import hashlib,json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb,ctx

import actual_prescribed_positive_jets as jets
from selected_three_coordinate_input import ID,ZIP,KIND
from actual_fixed_coordinate_knots import Atlas
from three_coordinate_curvature import move
from three_coordinate_convex_fit import Fit
from three_stretch_harmonic_load import coordinate_rows,audit as harmonic_audit
from full_normal_chord_prices import chords
from affine_conformal_rows import Periods
from physical_conormal_world import focal
from joint_period_physical_torus_step import points,unique_rows,distances,report
from finite_cylindrical_world_cones import spectrum

DEN=2**39
OUTPUT='three_anchored_world_coordinate_profiles_on_the_genuine_returned_odd_support_torus.json'
COEFF='complete_world_coordinate_profile_controls_on_the_changed_compact_torus.npz'


class Source:
    def __init__(self,path):
        b=json.loads((path/'bound_complete_physical_parent.json').read_text())
        if b['run']!=ID or b['sha256']!=ZIP:raise ArithmeticError('wrong three-coordinate physical parent')
        if KIND=='compact':
            A=jets.Returned(path);self.option=None;self.world=A.world;self.mark=A.marks;self.image=A.image
            self.peak=A.labels[0];self.hot=A.labels.copy();self.hot_times=A.witness_t
        elif KIND=='metric_jet':
            class Before:
                def __truediv__(self,key):
                    if key=='bound_complete_physical_parent.json':
                        return SimpleNamespace(read_text=lambda:json.dumps({'run':jets.ID,'sha256':jets.ZIP}))
                    return path/key
                def __getattr__(self,key):return getattr(path,key)
                def __fspath__(self):return str(path)
            A=jets.Returned(Before());r=json.loads((path/jets.OUTPUT).read_text())
            if r['parent_world']!=A.world or r['target']!=A.ref.sha or not np.array_equal(r['labels'],A.labels):
                raise ArithmeticError('different peak or fixed comparison')
            sel=r['selection'];self.option=r['options'][sel]
            self.world=hashlib.sha256((A.world+repr(self.option)).encode()).hexdigest() if sel else A.world
            self.mark=list(map(arb,r['signed']));self.image=arb(r['image'])
            j=r['independent_indices'].index(sel);sites=np.asarray(r['sites'][j]);side=np.argmax(r['independent'][j][:2])
            self.peak=sites[side,1:];self.hot=sites[:,1:];self.hot_times=sites[:,0]
        else:raise ValueError('unsupported world parent')
        self.A=A;self.ref=A.ref;self.D=arb(A.d0);self.r=A.r;self.ts=A.A.ts
        self.required=A.A.qh;self.clock=A.clock;self.protected=A.protected
        self.mark_positions=self.frame(1.,self.protected,True)[0]

    def frame(self,t,q,registered):
        raw=self.A.frame(t,q,registered)
        if self.option is None:return raw
        disks,_=self.A.maps(t,self.A.base_jets(t),self.option)
        return jets.apply(raw,disks)


def rotate(raw,R):return tuple(a@R for a in raw)


class Orientation:
    def __init__(self,source,coeff=None):
        self.source=source;self.coeff=coeff;self.history={}

    def at(self,t):
        if self.coeff is None:return np.eye(3)
        if float(t) not in self.history:
            _,T,n,_=self.source.frame(t,self.source.peak[None,:],True)
            w=self.coeff@T[0];w=w/np.linalg.norm(w)
            R=np.stack((w,np.cross(n[0],w),n[0]),axis=1)
            if np.linalg.det(R)<.9999999:raise ArithmeticError('moving orthogonal world frame')
            self.history[float(t)]=R
        return self.history[float(t)]


def frames(source):
    _,T,n,_=source.frame(1.,source.peak[None,:],True)
    G=T[0]@T[0].T;M=source.ref.at(source.peak[None,:])[0]
    k,L=np.linalg.eigh(M);I=(L*k**(-.5))@L.T
    _,v=np.linalg.eigh(I@G@I);coeff=v[:,-1]@I
    coeff=np.rint(2**30*coeff/np.linalg.norm(coeff)).astype(np.int64)
    if coeff[np.argmax(abs(coeff))]<0:coeff=-coeff
    return [Orientation(source),Orientation(source,coeff)]


def blend(t,clock,bank):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2);u=(t-clock[j])/(clock[j+1]-clock[j])
    return ((1-u)*bank[j]+u*bank[j+1])/DEN


def period(A,R,data,q,t,shape):
    raw=rotate(A.frame(t,q,False),R.at(t))
    X,T,n,N=raw
    out=[]
    for K,co in data:
        xyz,first,second=K.apply(X,co)
        P=Periods((T*first[:,None,:]).reshape(*shape,2,3))
        out.append([distances(P.H[None],A.ref.period(shape))[0],P.density.mean()])
    return out


def evaluate(A,R,atlas,bank,clock,ts,q,sites,geom):
    H=A.ref.at(q);rows=np.zeros((len(bank),5));where=np.zeros((len(bank),5,3));near=[]
    for t in ts:
        raw=rotate(A.frame(t,q,True),R.at(t))
        if geom:other=rotate(A.frame(t,sites,False),R.at(t))
        for j,b in enumerate(bank):
            c=atlas.controls(blend(t,clock,b));p,d,d2=atlas.apply(raw[0],c)
            X,T,n,N=move(*raw,p,d,d2);e=spectrum(T,H)[0];v=e.max(0);ii=e.argmax(0)
            fk,fi=focal(T,N,limit=1);focus=A.r*np.sqrt(fk[0]);loc=q[fi[0]]
            if geom:
                p,d,d2=atlas.apply(other[0],c);X,T,n,N=move(*other,p,d,d2)
                g,gi=focal(T,N,limit=1)
                if A.r*np.sqrt(g[0])>focus:focus=A.r*np.sqrt(g[0]);loc=sites[gi[0]]
                pv,ix=chords(X,n,A.r);z=sites[ix[:,0]]
            else:pv=np.zeros(3);z=np.zeros((2,2))
            vv=np.r_[v,focus,pv[:2]];pp=np.vstack((q[ii],loc,z))
            for k in np.flatnonzero(vv>rows[j]):
                rows[j,k]=vv[k];where[j,k]=[t,*pp[k]]
    return rows,where


def audit(A,R,atlas,bank,clock):
    q=points((5,7),.343);ans=[]
    for t in (.283,.947,1.):
        raw=rotate(A.frame(t,q,True),R.at(t));a=blend(t,clock,bank)
        c=atlas.controls(a);d=atlas.controls(a,40)
        X,root,sec=atlas.apply(raw[0],c);X2,rr,ss=atlas.apply(raw[0],d,36)
        dif=max(abs(X2-X).max(),abs(rr-root).max(),abs(sec-ss).max())
        Y,U,n,N=move(*raw,X,root,sec);h=2**-18
        grads=[]
        for k in range(2):
            e=np.eye(2)[k]*h;res=[]
            for sign in (-1,1):
                j=rotate(A.frame(t,(q+sign*e)%1.,True),R.at(t));vals=atlas.apply(j[0],c)
                yy,tt,nn,dd=move(*j,*vals);res.append((yy,nn))
            grads+=[np.max(abs((res[1][0]-res[0][0])/(2*h)-U[:,k])),
                    np.max(abs((res[1][1]-res[0][1])/(2*h)-N[:,k]))]
        y,_,_=atlas.apply(A.mark_positions@R.at(1.),c)
        mark=float(abs(y-A.mark_positions@R.at(1.)).max())
        if dif>3e-9 or max(grads)>.007 or mark>2e-12:raise ArithmeticError(('physical coordinate primitive or true six-jet audit',t,dif,grads,mark))
        ans.append([t,float(dif),list(map(float,grads)),mark])
    return ans


def main():
    ctx.prec=192;path=Path('previous');out=Path('world');out.mkdir(exist_ok=True);A=Source(path)
    Rs=frames(A);atlases=[Atlas(A.mark_positions@R.at(1.),float(A.D)) for R in Rs]
    clock=np.unique(np.r_[0.,1.,A.hot_times,A.clock[::3],A.ts[::11],(np.arange(25)+.517)/25])
    work=unique_rows(np.vstack((A.hot,A.required[::17],points((27,31),.287))))
    H=A.ref.at(work);banks=[];allstats=[];harmonic_checks=[]
    hs=(23,27);hpoints=points(hs)
    for R,atlas in zip(Rs,atlases):
        parent=np.zeros((len(clock),atlas.total))
        b=np.repeat(parent[None],2,axis=0);stats=[]
        harmonic_checks.append(harmonic_audit(A,atlas,R.at(.487),.487,hs,hpoints))
        for j,t in enumerate(clock):
            if t==0.:continue
            raw=rotate(A.frame(t,work,True),R.at(t))
            for k,trust in enumerate((.02,.009)):
                model=Fit(atlas,raw,H,A.r,trust)
                objective=None
                if k:
                    vals,J,err,_=coordinate_rows(A,atlas,R.at(t),t,hs,hpoints)
                    factor=min(10.,.84/max(.06,float(abs(vals).max())))
                    objective=(factor*np.vstack((J,-J)),-factor*np.r_[vals,-vals])
                b[k,j],record=model.solve(objective)
                stats.append([float(t),trust,record])
        fields=[parent]
        for field in b:
            for step in (1.,.5,.25,.125):fields.append(step*field)
        ticks=np.rint(np.stack(fields)*DEN).astype(np.int64)
        _,indx=np.unique(ticks.reshape(len(ticks),-1),axis=0,return_index=True)
        banks.append(ticks[np.sort(indx)]);allstats.append(stats)
    wt=np.unique(np.r_[clock,A.ts[::4],(np.arange(61)+.337)/61])
    ht=np.unique(np.r_[wt,A.ts,A.clock,(clock[:-1]+clock[1:])/2,(np.arange(97)+.463)/97])
    sq=unique_rows(np.vstack((work,A.required[::5],points((41,47),.575))))
    data=[evaluate(A,R,K,b,clock,wt,sq,None,False) for R,K,b in zip(Rs,atlases,banks)]
    q=unique_rows(np.vstack((sq,A.required,*[w.reshape(-1,3)[:,1:] for _,w in data],points((51,57),.643))))
    sites=unique_rows(np.vstack((A.hot,A.A.A.g['BG'].x[::4],points((43,47),.313))))
    q=unique_rows(np.vstack((q,sites)))
    baseline,bs=evaluate(A,Rs[0],atlases[0],banks[0][:1],clock,ht,q,sites,True)
    budget=float(baseline[0,:2].max());allresults=[];best=None
    for h,(R,K,bank,(vv,ww)) in enumerate(zip(Rs,atlases,banks,data)):
        ids=[j for j in range(1,len(bank)) if vv[j,:2].max()<budget and vv[j,2]<1.]
        if not ids:allresults.append(dict(indices=[],values=[],sites=[]));continue
        vals,where=evaluate(A,R,K,bank[ids],clock,ht,q,sites,True)
        allresults.append(dict(indices=ids,values=vals.tolist(),sites=where.tolist()))
        for j,k in enumerate(ids):
            g=vals[j];price=float(g[:2].max())
            if price<budget and max(g[2:])<1. and (best is None or price<best[0]):best=(price,h,k)
    hh=best[1] if best else 0;ii=best[2] if best else 0
    R,K,B=Rs[hh],atlases[hh],banks[hh]
    finite=audit(A,R,K,B[ii] if ii else B[-1],clock)
    hx=points((39,43));value=[]
    for t in wt:
        data0=[(K,K.controls(blend(t,clock,B[j]))) for j in (0,ii)]
        value.append(period(A,R,data0,hx,t,(39,43)))
    rr=np.asarray(value);integrals=np.stack((rr[:,:,0].max(0),abs(np.log(rr[:,:,1]/rr[0,0,1])).max(0)),axis=1)
    # The true world displacement can also be bounded by integrating the exact polynomial basis.
    losses=[]
    if ii:
        for j,axis in enumerate(K.axes):
            left=0 if not j else K.sizes[j-1]
            arr=np.pad(B[ii,-1,left:K.sizes[j]],(0,1))[axis.dofs]
            largest=arb(0)
            for row in arr:
                u=[abs(arb(int(x))/DEN) for x in row]
                theta=sum(u,arb(0));c=arb('.65')*theta**2
                linear=(u[0]+u[1])/3+u[2]/12+u[3]/14
                remainder=(theta+c)**2/(8*(1-theta)**(arb(3)/2))
                h=(A.D/4)*((linear+c*arb(8)/15)/2+remainder)
                largest=max(largest,h.upper())
            losses.append(largest)
    loss=sum((z*z for z in losses),arb(0)).sqrt().upper()
    image=(A.image-loss).lower() if ii else A.image
    if image<=0:raise ArithmeticError('the finite amplitude left the protected unmarked range')
    sha=hashlib.sha256(A.world.encode()+clock.tobytes()+np.asarray(R.coeff if R.coeff is not None else [0,0],np.int64).tobytes()+B[ii].tobytes()).hexdigest() if ii else A.world
    inf=dict(parent=ID,source=A.world,world=sha,target=A.ref.sha,selected=[hh,ii],initial_D=str(A.D),
              signed=list(map(str,A.mark)),image=str(image),endpoint_shift_upper=str(loss),baseline=baseline[0].tolist(),comparison_grid=[len(ht),len(q),len(sites)],
              independent=allresults,working=[v.tolist() for v,_ in data],models=allstats,integral_comparison=integrals.tolist(),true_period_derivative=harmonic_checks,audits=finite)
    report(out,OUTPUT,inf)
    np.savez_compressed(out/COEFF,clock=clock,terminal_rotations=np.stack([R.at(1.) for R in Rs]),material_axis=np.asarray(Rs[1].coeff),material_label=A.peak,selected=np.asarray([hh,ii]),denominator=DEN,**{'field'+str(i):v for i,v in enumerate(banks)})
    print('three positive anchored world-coordinate fields',dict(selected=[hh,ii],actual_peak=best,baseline=inf['baseline'],
          grid=inf['comparison_grid'],independent=allresults,signed=inf['signed'],image=str(image),integrals=integrals.tolist(),
          harmonic_checks=harmonic_checks,audits=finite),flush=True)


if __name__=='__main__':main()
