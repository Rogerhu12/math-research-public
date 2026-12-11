"""Move raw torus coefficients and the actual conformal pole together after the returned terminal search."""
import json
from pathlib import Path
from copy import copy

import numpy as np
from flint import arb,ctx

import change_the_terminal_marked_class_of_the_actual_integer_torus as previous
import finite_joint_pole_area_window as joint
from selected_previous_terminal_torus import ID,ZIP

local=previous.local
saved=local.saved
fit=local.fit
reg=local.reg
ends=previous.ends
OUT='one_more_actual_terminal_world_and_conformal_pole_with_both_motion_signs_and_marked_classes.json'
PAR='the_last_integer_torus_knots_and_the_independent_additive_conformal_pole_time_coefficients.npz'


def restore():
    p=Path('previous');incoming=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if incoming['run']!=ID or incoming['sha256']!=ZIP:raise ArithmeticError('different terminal world')
    r=json.loads((p/previous.OUT).read_text())
    if not r['finished']:raise ArithmeticError('partial previous terminal world')
    old=previous.ID,previous.ZIP
    try:
        previous.ID,previous.ZIP=ID,ZIP;base,interior=previous.restore()
    finally:previous.ID,previous.ZIP=old
    K=base[0];old_terminal=K[-1].copy()
    if fit.digest(K)!=r['parent_world'] or fit.digest(K[327:])!=r['unchanged_terminal_input_sha']:
        raise ArithmeticError('incorrect raw tail before restored changes')
    if r['selected']>=0:
        with np.load(p/previous.PAR) as ze:
            Y=ze['terminal_integer_world'];idx=int(ze['indices'][0])
            if int(ze['selected'])!=r['selected'] or not np.array_equal(Y[0],K[idx]):
                raise ArithmeticError('old terminal seam')
            K[idx:]=Y
        if fit.digest(K)!=r['world_sha']:raise ArithmeticError('old terminal world hash')
    return base,old_terminal,r


class Section(local.Section):
    def at_both(self,P,change):
        base=self.pole
        try:
            self.pole=base+change
            return self.at(P)
        finally:self.pole=base

    def combined_derivative(self):
        out,d=super().linearize();step=2.**-36
        extra=[[] for _ in d]
        for k in np.eye(3):
            values=self.at_both(self.P.astype(complex),1j*step*k)
            for store,result in zip(extra,values):store.append(result.imag/step)
        return out,[np.concatenate((v,np.stack(q))) for v,q in zip(d,extra)]

    def actual_check(self,d,modes):
        raw=(.012*np.cos(np.arange(180)*.17)).reshape(-1,3);pole=np.array([.014,-.006,.019]);h=2.**-15
        a=self.at_both(self.P+h*(modes@raw),h*pole);b=self.at_both(self.P-h*(modes@raw),-h*pole)
        c=np.r_[raw.ravel(),pole];errors=[]
        for u,v,V in zip(a,b,d):
            expected=np.einsum('a,a...->...',c,V);fd=(u-v)/(2*h)
            errors.append(float(np.max(abs(fd-expected)/(1+abs(fd)+abs(expected)))))
        if max(errors)>2e-6:raise ArithmeticError(('joint polynomial world and pole derivative',errors))
        return errors


def coefficients(t,ts,ids,c):
    i,a=reg.time_row(ts[ids],t);h=a[1]**2*(3-2*a[1])
    return (1-h)*c[i]+h*c[i+1]


def signed_bounds(K,bnew,g,ep):
    if int(g['maps']['denominator'])!=ends.BDEN:raise ArithmeticError('wrong terminal pole ticks')
    lo,hi=ends.endpoint_area(K[-1],ends.I(bnew.astype(float)/ends.BDEN))
    initlo,inithi=map(arb,ep['raw_area'][0]);sl=(initlo/hi).sqrt().lower();su=(inithi/lo).sqrt().upper()
    q=fit.points((25,29));c=g['c'];chart=g['chart'];D=arb(ep['raw_diameter'])
    den=[int(chart['denominator'])]*len(chart['layers'])+[int(c['chart_denominator'])]
    mats=[[z[k] for z in chart['layers']]+[c['chart'][g['ix']][k]] for k in (0,-1)]
    poles=[[arb(int(x))/ends.BDEN for x in v] for v in (g['maps']['centers'][0],bnew)]
    sg=[]
    for sign,data in zip((1,-1),ep['signed']):
        ids=data['labels']
        if not set(ids).issubset(g['locks'].labels):raise ArithmeticError('material anchor moved')
        xy=[[ends.transformed(ends.mapped_endpoint(K[k],q[i],mats[e],den,g['f']['registered_shift'][k]),poles[e])
            for i in ids] for k,e in ((0,0),(-1,1))]
        A,B,T=ends.quadratic(*xy,dict(labels=list(range(len(ids))),weights=data['weights'],sign=sign))
        value=A+B*sl**2-2*T*sl if T/B<sl else A+B*su**2-2*T*su if T/B>su else A-T*T/B
        sg.append((value.sqrt()/D).lower() if value>0 else arb(0))
    xy=[np.array(ends.transformed(ends.at(K[-1],q,reg.DEN),poles[-1]),object) for q in ep['terminal_chord_labels']]
    d=xy[0]-xy[1];chord=(d@d).sqrt().lower()
    image=(arb(ep['physical_s0'][0])*(sl*chord-D)/2).lower()
    return dict(valid=bool(min(sg)>arb(3)/10 and image>0),signed=list(map(str,sg)),image=str(image),
                true_new_chord=str(chord),raw_area=list(map(str,[lo,hi])),relative_area_scale=list(map(str,[sl,su])))


def main():
    ctx.prec=186;out=Path('world');out.mkdir(exist_ok=True)
    base,old_end,old=restore();K,ts,g,layers,ref,ep,heldq,held,gt,spots=base
    model=saved.Movie(K,ts,g,layers);modes=local.wave_coefficients()
    ids=np.array([327,330,332]);n=len(ids);banks=np.zeros((2,n,60,3),np.int64);poles=np.zeros((2,n,3),np.int64)
    radius=np.nextafter(float((arb(ep['initial_physical_diameter'])/10).upper()),np.inf)
    S=dict(parent_world=fit.digest(K),old_terminal_input=fit.digest(K[327:]),original=saved.WORLD,work=[],selected=-1,finished=False)
    keep={};possible={}
    def store():
        fit.report(out,OUT,S)
        np.savez_compressed(out/PAR,clock=ts[ids],indices=ids,field_ticks=banks,pole_ticks=poles,
            raw_denominator=local.DEN,pole_denominator=ends.BDEN,selected=S['selected'],**keep,**possible)
    def station(q,qg,grid):
        st=model.state(0.);T=model.jets(0.,q,st,1);W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        qh=fit.points(grid);T=reg.Basis(qh,*reg.SH,1).jets(K[0]/reg.DEN)[:,1:3];H=local.Periods(T.reshape(*grid,2,3)).H
        return W,qh,H
    q=fit.unique_rows(np.vstack((fit.points((39,43),.183),spots[:,1:3],heldq[::10])))
    qg=fit.unique_rows(np.vstack((fit.points((35,41),.543),g['BG'].x[::3],spots[:,1:3])))
    grid=(31,35);W,qh,H=station(q,qg,grid);peak=0.;store()
    for k in range(ids[0],ids[-1]+1):
        t=float(ts[k]);Y=W@model.jets(t,q,model.state(t),1);e=np.linalg.eigvalsh(Y@Y.swapaxes(1,2));peak=max(peak,1-e[:,0].min(),e[:,1].max()-1)
    for j,k in enumerate(ids[1:],1):
        t=float(ts[k]);s=Section(model,t,q,qg,qh,W,modes,True)
        (T,F,Th),(E,B,dH)=s.combined_derivative()
        if k==332:S['world_and_pole_derivative']=s.actual_check([E,B,dH],modes)
        baseline=local.spectrum(Th,(H,grid))
        oldsection=copy(s);oldsection.L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
        old_raw=oldsection.L@np.linalg.inv(s.L)@T
        old_ev=np.linalg.eigvalsh(old_raw@old_raw.swapaxes(1,2))
        old_peak=float(max(1-old_ev[:,0].min(),old_ev[:,1].max()-1))
        for method,(factor,eta) in enumerate(((1.0001,1.5),(.998,4.))):
            lim=min(.9999,peak*factor);window=joint.JointPolePhysicalWindow(s,g['astar'],lim,.00065,eta)
            if k==332:S.setdefault('area_checks',[]).append(window.check(.001*np.cos(np.arange(183)*.4)))
            if method==1:
                other=joint.JointPolePhysicalWindow(oldsection,g['astar'],max(.32212,.994*old_peak),.00065,eta)
                first=window
                class BothTargets:
                    def rows(self,c):return first.rows(c)+other.rows(c)
                window=BothTargets()
            trials=local.cone.register_at_time(T,E,F,B,Th,dH,grid,H,radius,g['fun'],
                np.r_[np.full(180,.06),[.006]*3],None,lim,True,1.6,window)
            possible[f'physical_directions_{k}_{method}']=trials
            best=baseline
            for i in sorted(set([0,len(trials)//2,len(trials)-1])) if len(trials) else []:
                direction=trials[i,:183]
                for gain in (1.,.5,.25,.125,.0625,.015625,.00390625):
                    d=np.rint(gain*local.DEN*direction[:180]).astype(np.int64).reshape(60,3)
                    b=np.rint(gain*ends.BDEN*direction[180:]).astype(np.int64)
                    P=K[k]+np.rint((reg.DEN/local.DEN)*(modes@d)).astype(np.int64)
                    U,XX,A=s.at_both(P/reg.DEN,b/ends.BDEN)
                    v=np.linalg.eigvalsh(U@U.swapaxes(1,2));e=max(1-v[:,0].min(),v[:,1].max()-1)
                    if e>peak+1.e-9 or max(saved.shape_rows(XX,radius,g['fun']))>=1.:continue
                    h=local.spectrum(A,(H,grid))
                    if h<best-1.e-8:best=h;banks[method,j]=d;poles[method,j]=b
            S['work'].append([int(k),method,float(baseline),float(best)]);store()
    q=fit.unique_rows(np.vstack((heldq,q,fit.points((49,53),.623))))
    qg=fit.unique_rows(np.vstack((qg,g['BG'].x,fit.points((45,53),.591),fit.points((61,67),.749))))
    grid=(43,47);W,qh,H=station(q,qg,grid);V0=np.linalg.inv(np.linalg.cholesky(ref.at(q)))@np.linalg.inv(W)
    choices=[(0,0.)]+[(k,h) for k in (0,1) for h in (1.,.5,.25,.0625)]
    worlds=[previous.new_knots(K,ts,ids,banks[k],modes,h) for k,h in choices]
    bs=[np.rint(h*poles[k]).astype(np.int64) for k,h in choices]
    times=np.unique(np.r_[held,gt,ts,(ts[:-1]+ts[1:])/2,ts[327]+(1-ts[327])*(np.arange(53)+.433)/53]);times=times[times>=ts[327]]
    scores=np.zeros((len(choices),8));terminal=np.zeros(len(choices))
    for k,t in enumerate(times):
        s=Section(model,t,q,qg,qh,W,modes,False)
        for i,Y in enumerate(worlds):
            db=coefficients(t,ts,ids,bs[i])/ends.BDEN
            U,F,A=s.at_both(reg.mix(ts,t,Y)/reg.DEN,db)
            v=np.linalg.eigvalsh(U@U.swapaxes(-1,-2));Z=V0@U;v0=np.linalg.eigvalsh(Z@Z.swapaxes(-1,-2))
            h=local.spectrum(A,(H,grid));scores[i]=np.maximum(scores[i],np.r_[1-v[:,0].min(),v[:,1].max()-1,
                1-v0[:,0].min(),v0[:,1].max()-1,saved.shape_rows(F,radius,g['fun']),h])
            if t==ts[-1]:terminal[i]=h
        if (k+1)%15==0:S.update(compared_times=k+1,finite=scores.tolist());store()
    S.update(grid=[len(times),len(q),len(qg),*grid],finite=scores.tolist(),terminal_marked=terminal.tolist(),choices=choices,endpoint_bounds={})
    valid=[i for i in range(1,len(choices)) if max(scores[i,:2])<=max(scores[0,:2])+1e-9 and
        max(scores[i,4:7])<1. and terminal[i]<terminal[0]-1e-7]
    preserved=[i for i in valid if max(scores[i,2:4])<=.3221719308253812]
    decreased=[i for i in valid if max(scores[i,2:4])<=max(scores[0,2:4])+1e-9]
    S['also_within_third_frozen_target']=preserved;S['nonincreasing_frozen_local_peak']=decreased
    for i in sorted(preserved or decreased or valid,key=lambda z:(max(0.,scores[z,7]-scores[0,7]-1e-7),terminal[z])):
        Y=worlds[i];b=g['maps']['centers'][-1]+bs[i][-1];endpoint=signed_bounds(Y,b,g,ep)
        S['endpoint_bounds'][str(i)]=endpoint;store()
        if not endpoint['valid']:continue
        S.update(selected=i,raw_world=fit.digest(Y),endpoint=endpoint)
        keep.update(accepted_integer_tail=Y[327:],accepted_pole_ticks=bs[i]);store()
        initial=json.loads((Path('previous')/'directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json').read_text())
        H0=list(map(arb,initial['matrices'][list(map(int,initial['knots'])).index(0)]))
        M,work=local.directed.integrate([Y[-1]],out);l,u=local.directed.distance(H0,M[0])
        S.update(new_terminal_marked_bounds=list(map(str,[l,u])),directed_quadrature_work=work,
            strict_terminal_improvement=bool(u<arb(old.get('directed_terminal_after',old['directed_terminal_before'])[0])))
        break
    S['finished']=True;store()
    print('world and pole on the registered terminal torus', {k:S.get(k) for k in ('grid','selected','endpoint','terminal_marked',
          'new_terminal_marked_bounds','strict_terminal_improvement','finite')},flush=True)


if __name__=='__main__':main()
