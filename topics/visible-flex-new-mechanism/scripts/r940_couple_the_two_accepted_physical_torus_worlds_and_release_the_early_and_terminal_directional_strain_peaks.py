"""Combine the actual two retained physical tori and add two integrable fields at the measured strain extrema."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog

import affine_conformal_rows as aff
import both_marked_rows_on_all_whole_knots as prior
import cubic_pole_registered_torus as curved
import joint_early_frozen_and_late_harmonic_loads_on_one_closed_torus as other
from selected_actual_torus_inputs_for_the_two_directional_strain_fields import ID,ZIP

reg=curved.reg;fit=prior.fit
OUT='combined_early_and_terminal_strain_fields_on_the_two_actual_accepted_closed_physical_tori.json'
PAR='the_attained_complete_spatial_torus_and_registered_control_fields_after_two_worlds_are_combined.npz'
DEN=2**24
K0='2d663fd9090eebb530d104d13f718058814d65baf8b46f5d62126d9fa9644af5'
YA='af2cb7b35a4c6e1248c703380ee6893bb69bd8c51d40544bde5f8dda821ebdc8'
YB='a5bcc6755836a76645f21c9cfecc93987df1ffb6cea44391bc90a49cadffef46'


def harmonic_response(H,dT):
    gram=dT@H.T.swapaxes(-1,-2)+H.T@dT.swapaxes(-1,-2)
    inv=H.inverse
    trace=np.einsum('...ij,...ji->...',inv,gram)
    dc=.5*trace[...,None,None]*H.C-H.density[...,None,None]*(inv@gram@inv)
    dh=(H.D.swapaxes(-1,-2)@dc@H.D).mean((0,1))
    half=.5*np.trace(np.linalg.solve(H.H,dh))
    return [dh[0,0]/H.H[0,0]-half,(dh[0,1]-H.H[0,1]*half)/np.sqrt(np.linalg.det(H.H))]


def physical_fields(Y,movie,ref,ts,sites):
    centers=np.asarray(sites)[:,1:3];L=np.linalg.inv(np.linalg.cholesky(ref.at(centers)))
    ng,mg=Y.shape[1:3];uv=np.stack(np.meshgrid(np.arange(ng)/ng,np.arange(mg)/mg,indexing='ij'),axis=-1)
    out=np.empty((2,*Y.shape),np.int64)
    for k,t in enumerate(ts):
        c=fit.context_at(movie.g,ts,float(t),movie.layers)
        z,J,_=movie.material(centers,float(t),c);B=reg.Basis(z,*reg.SH,1)
        raw=B.jets(Y[k]/reg.DEN)
        mp=movie.g['maps'];j,w=reg.time_row(mp['knots'],float(t));b=w@(mp['centers'][j:j+2]/int(mp['denominator']))
        tangent=L@J@reg.rational_jets(raw,b)[:,1:3]
        _,E=np.linalg.eigh(tangent@tangent.swapaxes(1,2))
        for a in range(2):
            cov=E[a,:,a]@L[a]@J[a];axis=cov@raw[a,1:3]
            cov/=np.linalg.norm(cov);axis/=np.linalg.norm(axis)
            gap=(uv-z[a]+.5)%1.-.5
            cut=np.maximum(0.,1.-np.sum(gap*gap,axis=2)/.135**2)**4
            out[a,k]=np.rint(reg.DEN*.21*(gap@cov*cut)[...,None]*axis).astype(np.int64)
    return out


def center(raw,area,b):
    kernel=reg.rational_jets(area,b)
    rho=np.linalg.norm(np.cross(kernel[:,1],kernel[:,2]),axis=1)
    return reg.rational_jets(raw,b)[:,1:3]/np.sqrt(rho.mean())


def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda a:json.loads((p/a).read_text())
    bind=read('bound_complete_physical_parent.json');ray=read(prior.OUT);ob=read(other.OUT)
    if bind['run']!=ID or bind['sha256']!=ZIP or not ray['finished'] or not ob['finished']:
        raise ArithmeticError('wrong completed parent objects')
    prior.ID,prior.ZIP=ID,ZIP
    K,ts,g,layers,ref,old,spots,q,held,gt,_,_,_=prior.restore(p)
    with np.load(p/prior.PAR) as z:A=z['raw_world'].copy();m=z['added_material'].copy()
    with np.load(p/other.PAR) as z:
        B=z['integer_world'].copy()
        if not np.array_equal(z['clock'],ts) or not np.array_equal(z['pole_centers'],g['maps']['centers']):
            raise ArithmeticError('different actual clocks')
    with np.load(p/other.PRE) as z:base=z['integer_world'].copy()
    if [fit.digest(z) for z in (K,A,B,base)]!=[K0,YA,YB,ob['source']]:
        raise ArithmeticError('incorrect initial, changed or secondary world')
    rec=ray['trials'][ray['selected']];ep=ray['endpoint'];sites=rec['held_sites']
    model=curved.Movie(A,ts,g,layers+[m]);waves=physical_fields(A,model,ref,ts,sites)
    field=[A-K,B-A,B-base,waves[0],waves[1]]
    knots=np.unique(np.r_[[0,1,2,3,4,7,12,25,51,90,140,164,193,238,280,302,315,321,327,330,332],
                     [np.argmin(abs(ts-foot[0])) for foot in sites]]).astype(int)
    port=np.array([np.interp(ts,ts[knots],v) for v in np.eye(len(knots))]).T
    train=np.unique(np.r_[ts[knots],(ts[knots][1:]+ts[knots][:-1])/2,held[::17],np.asarray(sites)[:,0],spots[::4,0]])
    train=train[(train>=0)&(train<=1)]
    hot=np.vstack((np.asarray(sites)[:,1:3],spots[:,1:3]))
    nearest=[int(np.argmin(np.sum(((q-z+.5)%1.-.5)**2,axis=1))) for z in hot]
    ix=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//631)),nearest]).astype(int)
    Q=q[ix];L=np.linalg.inv(np.linalg.cholesky(ref.at(Q)))
    qarea=reg.Basis(fit.points((97,109),.437),*reg.SH,1);hq=(27,31);bh=reg.Basis(fit.points(hq),*reg.SH,1)
    target=prior.coordinates(ref.period(hq));nvar=5*len(knots);xdata=[];rhs=[];diff=2**-13
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    initial_peak=max(rec['held_sides'])
    S=dict(reference=ref.sha,world=YA,secondary=YB,baseline=rec['held_sides'],knots=knots.tolist(),times=len(train),
           local_held_material=len(Q),trials=[],selected=None,finished=False)
    def save():fit.report(o,OUT,S)
    save()
    for t in train:
        j=int(np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2));js=[j,j+1]
        tau=np.asarray(reg.mix(ts,float(t),np.eye(len(ts))))[js]
        if abs(sum(tau)-1)>1.e-12:raise ArithmeticError('unexpected nonlocal physical interpolation')
        wset=np.flatnonzero(np.max(abs(port[js]),axis=0)>0)
        c=fit.context_at(g,ts,float(t),model.layers);z,J,_=model.material(Q,float(t),c)
        bt=reg.Basis(z,*reg.SH,1);P=reg.mix(ts,float(t),A)/reg.DEN
        mp=g['maps'];j0,w=reg.time_row(mp['knots'],float(t));b=w@(mp['centers'][j0:j0+2]/int(mp['denominator']))
        raw=bt.jets(P);area=qarea.jets(P);factor=np.sqrt(g['astar']);W=L@J
        T=factor*(W@center(raw,area,b));vals,vec=np.linalg.eigh(T@T.swapaxes(1,2))
        signs=np.array([-1.,1.]);selected=[np.argsort(signs[k]*(vals[:,k]-1))[-19:] for k in range(2)]
        M=np.concatenate([signs[k]*(vals[ids,k]-1) for k,ids in enumerate(selected)])
        h=aff.Periods(bh.jets(P)[:,1:3].reshape(*hq,2,3))
        e=prior.coordinates(h.H)-target
        Arows=np.zeros((len(M)+4,nvar+2));Arows[:len(M),-2]=-1;Arows[len(M):,-1]=-1
        for ki in wset:
            ow=tau*port[js,ki]
            for a,bank in enumerate(field):
                d=(ow[0]*bank[js[0]]+ow[1]*bank[js[1]])/reg.DEN
                u=bt.jets(d);v=qarea.jets(d)
                dT=factor*(W@(center(raw+diff*u,area+diff*v,b)-center(raw-diff*u,area-diff*v,b)))/(2*diff)
                dg=dT@T.swapaxes(1,2)+T@dT.swapaxes(1,2)
                line=np.concatenate([signs[k]*np.einsum('ni,nij,nj->n',vec[ids,:,k],dg[ids],vec[ids,:,k]) for k,ids in enumerate(selected)])
                dh=np.asarray(harmonic_response(h,bh.jets(d)[:,1:3].reshape(*hq,2,3)))
                Arows[:,ki*5+a]=np.r_[line,dh,-dh]
        xdata.extend(Arows);rhs.extend(-np.r_[M,e,-e])
    F=np.asarray(xdata);y=np.asarray(rhs)
    directions=[]
    for hw in (.12,.70):
        sol=linprog(np.r_[np.zeros(nvar),1.,hw],A_ub=F,b_ub=y,
                    bounds=([(-1.,1.)]*3+[(-.65,.65)]*2)*len(knots)+[(0.,2.)]*2,method='highs')
        if sol.success:
            d=np.rint(DEN*sol.x[:-2].reshape(-1,5)).astype(np.int64)
            if not any(np.array_equal(d,a) for a in directions):directions.append(d)
    save();data={};best=initial_peak;W=np.linalg.inv(np.linalg.cholesky(ref.at(q)));geom=dict(g)
    geom['material_map']=lambda x,t:fit.material(x,t,fit.context_at(g,ts,t,model.layers))
    geom['Hinv']=W;geom['q']=q;geom['BA']=qarea;g['BA']=qarea
    diameter=float(arb(ep['initial_physical_diameter']).upper());geom['D']=diameter;geom['proof']=ep
    geom['BG']=fit.Basis(fit.unique_rows(np.vstack((g['BG'].x,fit.points((45,53),.591),spots[:,1:3],fit.points((61,67),.749)))),*fit.SH,2)
    base_weights=np.rint(DEN*port).astype(np.int64)
    base_weights[np.arange(len(ts)),np.argmax(port,axis=1)]+=DEN-base_weights.sum(axis=1)
    if np.any(base_weights<0):raise ArithmeticError('invalid rounded time interpolation')
    quick=np.unique(np.r_[held[::7],np.asarray(sites)[:,0],spots[:,0],0.,1.]);order=np.r_[np.intersect1d(quick,held),np.setdiff1d(held,quick)]
    for i,d in enumerate(directions):
        for den in (1,4,16,64):
            gain=(base_weights@d+DEN//2)//DEN;Z=A.copy()
            for k,row in enumerate(gain):
                if int(np.max(abs(row)))*sum(int(abs(u[k]).max()) for u in field)>=2**61:raise ArithmeticError('integer world range')
                increment=sum(int(v)*u[k] for v,u in zip(row,field))
                Z[k]+=(increment+DEN*den//2)//(DEN*den)
            trial=dict(direction=i,denominator=den)
            S['trials'].append(trial);save()
            y,_,nt=prior.graph.incoming.previous.local_price(Z,ts,g,model.layers,Q,L,qarea,quick,best+1.e-7)
            trial.update(training_sides=y.tolist(),training_times=nt);save()
            if nt!=len(quick) or max(y)>=best-1.e-7:continue
            y,foot,nt=prior.graph.incoming.previous.local_price(Z,ts,g,model.layers,q,W,qarea,order,best-1.e-7)
            trial.update(held_sides=y.tolist(),held_times=nt,held_sites=foot.tolist());save()
            if nt!=len(order) or max(y)>=best-1.e-7:continue
            ca=fit.preserved(Z,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,ep)
            dr=float(arb(ca['initial_physical_diameter']).upper());trial.update(diameter=dr,signed=[v['lower'] for v in ca['signed']],image=ca['image_motion'])
            if min(map(arb,trial['signed']))<=arb(3)/10 or not arb(trial['image'])>0:save();continue
            hi=0.;nt=0
            for block in np.array_split(gt,max(1,(len(gt)+15)//16)):
                zz=fit.price(Z,ts,block,geom,())[0];nt+=len(zz);hi=max(hi,float(np.max(zz[:,2:4]))*dr/diameter)
                if hi>=1.:break
            trial.update(geometry=hi,geometry_times=nt);save()
            if hi>=1. or nt!=len(gt):continue
            best=float(max(y));S.update(selected=len(S['trials'])-1,changed=fit.digest(Z),endpoint=ca)
            data.update(raw_world=Z,accepted_ticks=gain,accepted_divisor=den)
            np.savez_compressed(o/PAR,source=YA,secondary=YB,knots=knots,material=m,**data);save()
    if S['selected'] is not None:
        Z=data['raw_world'];shape=(39,43);hgrid=reg.Basis(fit.points(shape),*reg.SH,1)
        marked=np.array([prior.coordinates(aff.Periods(hgrid.jets(z/reg.DEN)[:,1:3].reshape(*shape,2,3)).H) for z in Z])
        S['new_fixed_target_marked_coordinate_peaks']=np.max(abs(marked-prior.coordinates(ref.period(shape))),axis=0).tolist()
        S['new_marked_coordinate_ranges']=np.ptp(marked,axis=0).tolist()
    S['finished']=True;save()
    np.savez_compressed(o/PAR,source=YA,secondary=YB,knots=knots,directions=np.asarray(directions),material=m,**data)
    print('joint physical changes of two actual admitted torus worlds and their directional strain peaks',S,flush=True)


if __name__=='__main__':main()
