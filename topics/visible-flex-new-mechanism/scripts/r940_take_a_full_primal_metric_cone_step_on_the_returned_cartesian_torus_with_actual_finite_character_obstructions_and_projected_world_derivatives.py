"""Couple actual geometry, harmonic modes, and both primal tensor cones on the changed Cartesian torus."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from coupled_quotient import Real,physical,raw_basis
from wave_width import Improved
from new_coordinate import ModeWorld,Family,interp,World,Fourier,Anchors,ChartCertificate,increment,clock,basis_fields
from projected_station import ProjectedStation
from primal_cones import MaterialCones
from covector_world import material
import covector_rows as geom
from complete_primal import price_all
from return_jets import invariants,Retract
from shared_covector import signed,prices
from mode_quotient import FREQUENCIES,quotient
from strip_minimax import price,load,values
from scaled_waves import unit_hodge,scale_at,physical_weights,relative


def finite_support(k,p,q,s):
    ans=price(k,p,q,s)
    if ans['upper']-ans['lower']>3e-8:raise ArithmeticError(('two-time waveform bracket',ans['lower'],ans['upper']))
    ok=False
    for tol in (3e-8,2e-7,1e-6):
        ans['active']=np.flatnonzero(ans['errors']>ans['upper']-tol)
        try:g,h,w=load(k,p,q,s,ans);ok=True;break
        except ValueError:pass
    if not ok:
        raise ArithmeticError(('stationary phase support',len(k),ans['working'],ans['active']))
    return ans,g,h


def potential_pairs(m,k,scale,n=12):
    rows=[]
    for i in range(len(m)):
        for j in range(i):
            v=float((abs(abs(m[i])-abs(m[j]))/scale).max())
            rows.append((v,i,j))
    rows.sort(reverse=True)
    pairs=[(len(m)-1,0)];used=set(pairs)
    for _,i,j in rows:
        if min(max(abs(i-a),abs(j-b)) for a,b in pairs)<2:continue
        pairs.append((i,j));used.add((i,j))
        if len(pairs)>=n:break
    return pairs


def motion_rows(st0,st1,fixed,rec,nt,k,cap):
    q=[o.chart(fixed)[0] for o in (st0,st1)]
    X,V=zip(*[o.columns(p) for o,p in zip((st0,st1),q)])
    A=[];vv=[]
    for r in rec:
        ix=np.asarray(r['labels']);w=np.array(r['weights'],float);w/=w.sum()
        u=X[0][ix,0];v=X[1][ix,0];u=u-w@u;v=v-w@v
        a,_,b=np.linalg.svd((u.T*w)@v);R=(a*np.array([1.,1.,r['sign']*np.linalg.det(a@b)]))@b
        d=v-u@R;z=np.sqrt(w@np.sum(d*d,1));f=(w[:,None]*d)/(z*cap);vv.append(z/cap)
        left=np.einsum('pi,phi->h',-f@R.T,V[0][ix,0]);right=np.einsum('pi,phi->h',f,V[1][ix,0])
        # Endpoint material increments vanish at all registered witness images.
        for o,p in zip((st0,st1),q):
            bval=basis_fields(p[ix],o.b,o.anchor)[0]
            if abs(bval).max()>2e-8:raise ArithmeticError('weighted endpoint is not fixed by the actual material variation')
        A.append(-physical(left,0.,nt,k)-physical(right,1.,nt,k))
    return np.asarray(vv),vstack(A)


def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    fam=Family(prev);raw=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');cap=float(raw['diameter_cap'])
    oc=np.load(prev/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz')
    ac=Anchors(oc['anchors']);old=list(zip(oc['steps'],oc['coefficients']));b=Fourier(4);b5=Fourier(5)
    p0=np.load(prev/'joint-normal-and-anchored-two-coordinate-control-on-the-thick-quartic.npz')['coefficients']
    p1=np.load(prev/'quartic-world-step-against-the-three-physical-endpoint-obstructions.npz')['coefficients']
    lc=np.load(prev/'positive-material-map-after-the-returned-three-mode-physical-step.npz')
    middle=list(zip(lc['steps'],lc['controls']))
    xyz=np.load(prev/'coupled-real-cartesian-and-positive-material-torus-controls.npz')['coefficients']
    # The preceding wave audit retained its physical moment bank. Its optional three trial chart layers did not reach disk.
    # Start from the fully retained Cartesian step and its own complete material chart.
    last=[]
    tb=np.load(prev/'short-harmonic-character-bank-of-the-returned-cartesian-images.npz');freq=tb['k'];bank=tb['m'];ht=tb['times']
    known=np.load(prev/'full-cartesian-and-material-step-3.npz');reference_z=known['z']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    fixed=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    ref=None;cache={}
    def world(t):
        nonlocal ref
        if float(t) not in cache:
            oo=World(fam,t,interp(t,raw['times'],raw['coeff']),*(ref if ref is not None else [None,None]))
            if ref is None:ref=[oo.ref_H,oo.ref_area]
            w=Real(ModeWorld(oo,t,b,ac,old,p0,p1),t,b5,ac,middle)
            cache[float(t)]=Improved(w,t,xyz,b,ac)
        return cache[float(t)]
    def chart(z,t):
        q,J=world(t).chart(z)
        for a,C in last:q,J=increment(q,J,t,C,b5,ac,a)
        return q,J
    def register(t,points,at=None,direction=None,scale=0.):
        q,J=chart(points,t)
        if direction is not None:q,J=increment(q,J,t,direction[:,3:],b,ac,scale)
        Y=world(t).actual(q) if at is None else at(q)
        V=J.swapaxes(1,2)@Y[:,1:3]
        return V@V.swapaxes(1,2)
    def coeff(o):
        rho=o.density/o.density.sum()
        return np.einsum('ij,ijk->k',rho,np.exp(2j*np.pi*(o.U@freq.T)))
    world(0.);sh=(75,83);mesh=material(sh,0.)
    H=unit_hodge(invariants(world(0.).actual(mesh),sh)[1].H);s=scale_at(freq,H,H,0.)
    pp=potential_pairs(bank,freq,s,15)
    pair_brackets=[]
    for i,j in pp:
        d=relative(freq,bank[i],bank[j],H,H)
        pair_brackets.append([float(ht[i]),float(ht[j]),d['lower'],d['upper'],len(d['working'])])
    print('full-character single-translation brackets in necessary common-metric units',pair_brackets,flush=True)
    # Incorporate the old independent time/material maximum in the primal matrix constraints.
    coarse=material((39,45),.447);scan_times=ht
    gg=np.array([register(t,reference_z) for t in scan_times]);table,target=price_all(gg,20)
    source_Q=np.linalg.inv(np.linalg.cholesky(known['target']));replay_spectrum=np.linalg.eigvalsh(source_Q@gg@source_Q.swapaxes(-1,-2))
    replay_error=max(replay_spectrum.max()-1,1-replay_spectrum.min())
    if abs(replay_error-.4707100715937964)>2e-8:raise ArithmeticError(('the retained actual physical field under its own stored SPD reference',replay_error))
    Q=np.linalg.inv(np.linalg.cholesky(target));eu=np.linalg.eigvalsh(Q@gg@Q.swapaxes(-1,-2))
    worst=np.maximum(eu[:,:,-1]-1,1-eu[:,:,0])
    iz=np.argsort(-worst.max(0))[:300];it=np.argsort(-worst.max(1))[:14];del gg,eu
    times=np.unique(np.r_[np.linspace(0,1,27),ht[it],np.ravel([[ht[i],ht[j]] for i,j in pp])])
    points=np.unique(np.vstack([coarse,reference_z[iz],ac.extra_points(.395,5)]),axis=0)
    nt=13;k=b.size;n=5*k*nt;stations=[ProjectedStation(world(t),t,b,ac,nt,chart,sh) for t in times]
    G=np.array([register(t,points) for t in times]);cones=MaterialCones(G,.018,20,all_sites=True);nr=3*len(cones.ids)
    wave=np.array([coeff(o.harm) for o in stations]);B=[];rhs=[];elastic=[]
    geom.world_columns=lambda w,z,base:w.columns(z)
    foot=material((143,157),.417)
    def add(M,y,c):
        B.append(csr_matrix(M));rhs.extend(np.asarray(y).ravel());elastic.extend(np.broadcast_to(c,(len(np.asarray(y).ravel()),)).tolist())
    for o in stations:
        v,J=geom.geometric_rows(o,foot,b,cap,-1 if o.t==0 else 1 if o.t==1 else 0)
        add(physical(J,o.t,nt,k),np.maximum(-v,0.),0.)
    mv,A=motion_rows(stations[0],stations[-1],fixed,rec,nt,k,cap);add(A,mv-.3200,0.)
    Jm={}
    def pull(i,v):
        if i not in Jm:Jm[i]=stations[i].integrated_metric_columns()
        L=physical_weights(stations[i].harm,freq,v).reshape(-1,2,2)
        return physical(np.einsum('pab,pabh->h',L,Jm[i]),times[i],nt,k)
    selected=[(int(np.flatnonzero(times==ht[i])[0]),int(np.flatnonzero(times==ht[j])[0])) for i,j in pp]
    wave_values=[]
    for i,j in selected:
        d,g,h=finite_support(freq,wave[i],wave[j],s);wave_values.append((d,g,h,i,j))
    max_wave=max(w[0]['upper'] for w in wave_values);endpoint=wave_values[0][0]['upper']
    for d,g,h,i,j in wave_values:
        goal=endpoint if (i,j)==selected[0] else max_wave
        add(pull(i,g)+pull(j,h),[goal-d['upper']],-.5*goal/cones.e)
    old3=[int(np.flatnonzero((freq==v).all(1))[0]) for v in FREQUENCIES]
    for l in old3:
        diff=abs(wave[-1,l])-abs(wave[0,l])
        e=np.zeros(len(freq),complex);f=e.copy();e[l]=np.sign(diff)*wave[-1,l]/abs(wave[-1,l]);f[l]=-np.sign(diff)*wave[0,l]/abs(wave[0,l])
        add(pull(len(times)-1,e)+pull(0,f),[0.],-.2*abs(diff)/cones.e)
    Jm.clear()
    M=vstack(B,format='csr');A0=hstack([M,csr_matrix((M.shape[0],nr)),np.array(elastic)[:,None]],format='csr')
    def jvp(i,ids,v):return stations[i].ray_rows(points[ids],v)
    sections=cones.initial();MA=[];ya=[];history=[]
    # An uncorrected endpoint Fourier increment vanishes at the witnesses. This suppresses sharp correction jets.
    P=basis_fields(ac.z,b)[0];eq=np.zeros((4*len(P),n))
    for j,(node,component) in enumerate([(0,3),(0,4),(nt-1,3),(nt-1,4)]):
        eq[j*len(P):(j+1)*len(P),(node*5+component)*k:(node*5+component+1)*k]=P
    eq=hstack([csr_matrix(eq),csr_matrix((len(eq),nr+1))],format='csr')
    bounds=np.r_[np.tile(np.repeat([.0014,.0014,.0014,.00085,.00085],k),nt),np.full(nr,.043)]
    freed=np.zeros(len(cones.ids),dtype=bool)
    for it in range(5):
        for _,_,ids,_ in sections:freed[cones.local[ids]]=True
        bound=bounds.copy();bound[n:]=np.repeat(.043*freed,3)
        A,y=cones.generate(sections,jvp,n);MA.append(A);ya.append(y)
        sol=linprog(np.r_[np.zeros(n+nr),1.],A_ub=vstack([A0,*MA],format='csr'),b_ub=np.r_[rhs,np.concatenate(ya)],
            A_eq=eq,b_eq=np.zeros(eq.shape[0]),bounds=[(-v,v) for v in bound]+[(-.055,.002)],method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        C=sol.x[:n].reshape(nt,5,k);S=sol.x[n:-1]
        change=np.array([o.directional_gram(points[cones.ids],C) for o in stations])
        exc,sections=cones.separate(change,S,sol.x[-1])
        history.append([it,A.shape[0],sol.fun,exc,sum(len(v[2]) for v in sections)])
        if not sections:break
    print('projected primal entire pencils, worst retained physical finite-character rows',history,
          len(cones.ids),cones.e,max_wave,endpoint,max(o.return_defect for o in stations),flush=True)
    # Independent JVP test on the final actual world/material direction.
    fd=[]
    for i in [0,len(times)//2,len(times)-1]:
        o=stations[i];sample=points[cones.ids[:8]];rng=np.random.default_rng(39081+i);v=rng.normal(size=(len(sample),2));v/=np.linalg.norm(v,axis=1)[:,None]
        g=(o.ray_rows(sample,v)@C.ravel());ep=2e-4
        actual=[]
        for a in [-ep,ep]:
            at,_=o.returned(C,a);Y=register(o.t,sample,at,C,a);actual.append(np.einsum('pa,pab,pb->p',v,Y,v))
        abs_error=float(abs(g-(actual[-1]-actual[0])/(2*ep)).max())
        cross=float(abs(g-np.einsum('pa,pab,pb->p',v,o.directional_gram(sample,C),v)).max())
        if abs_error>3e-5 or cross>1e-8:raise ArithmeticError(('projected true metric differential',abs_error,cross))
        fd.append([abs_error,cross])
    size=ChartCertificate(ac,b).bound(C[:,3:]);maxstep=1. if size==0 else 2.**min(0,int(np.floor(np.log2(.88/float(size)))))
    scales=np.array([0.,.125,.25,.5,1.])*maxstep
    np.savez_compressed(out/'actual-primal-cone-and-harmonic-character-world-direction.npz',direction=C,step_bounds=scales,held_time=ht,areas=H)
    test=np.unique(np.r_[ht,(np.arange(43)+.639)/43]);probe=np.vstack([reference_z,material((37,43),.729)])
    gp=material((155,167),.193);gh=[[] for _ in scales];gg=[[] for _ in scales];ww=[[] for _ in scales];mc=[[] for _ in scales];rs=[]
    stmap={o.t:o for o in stations}
    for t in test:
        o=stmap.get(t)
        if o is None:o=ProjectedStation(world(t),t,b,ac,nt,chart,sh)
        q0,J0=chart(probe,t)
        # Each function evaluates the same projected spatial increment before its own nonlinear period/area return.
        W,V=o.actual_direction(mesh,C);X,U=o.actual_direction(gp,C)
        if t in (0.,1.):
            mz,_=chart(fixed,t);Xm,Vm=o.actual_direction(mz,C)
        for l,a in enumerate(scales):
            cc,r,_=o.op.return_to_target(W+a*V,o.old.form.b,o.old.scale)
            def act(A,B):return Retract(A+a*B,o.old.form.b,o.old.scale).apply(cc)
            ww[l].append(coeff(invariants(act(W,V),sh)[1]));gh[l].append(prices(act(X,U),cap/10,t in (0.,1.)))
            q,J=increment(q0,J0,t,C[:,3:],b,ac,a);Y,dY=o.actual_direction(q,C);Y=act(Y,dY)
            tau=J.swapaxes(1,2)@Y[:,1:3];gg[l].append(tau@tau.swapaxes(1,2));rs.append(float(abs(r).max()))
            if t in (0.,1.):mc[l].append(act(Xm,Vm)[:,0])
    result=[];indices=[int(np.flatnonzero(test==u)[0]) for u in ht]
    for l,a in enumerate(scales):
        G=np.array(gg[l]);mm=np.array(ww[l]);pr,target=price_all(G,20)
        old,H0=price_all(G[indices,:len(reference_z)],20)
        ids=potential_pairs(mm,freq,s,16);qvals=[price(freq,mm[i],mm[j],s)['upper'] for i,j in ids]
        g=np.array(gh[l]);m=np.array(signed(*mc[l],rec))/cap
        row=dict(step=a,whole=pr,prior_table=old,terminal_full_character=qvals[0],largest_selected_character=max(qvals),
                 old_three=abs(abs(mm[-1,old3])-abs(mm[0,old3])).tolist(),focus=g[:,0].max(),ball=g[:,1].max(),
                 diameter=g[g[:,2]>0,2].tolist(),signed=m.tolist())
        print('true physical Loewner and finite harmonic character candidate',row,flush=True);result.append(row)
        np.savez_compressed(out/f'primal-character-candidate-{l}.npz',time=test,k=freq,m=mm,points=probe,H=target)
    (out/'actual-projective-primal-material-and-world-cone-harmonic-trials.json').write_text(json.dumps(
        dict(physical=history,held=result,absolute_wave_brackets=pair_brackets,
             starting_terminal_wave=wave_values[0][0]['upper'],fd=fd,return_error=max(rs),chart_global_derivative=float(size)),
        default=lambda x:x.item()))
if __name__=='__main__':main()
