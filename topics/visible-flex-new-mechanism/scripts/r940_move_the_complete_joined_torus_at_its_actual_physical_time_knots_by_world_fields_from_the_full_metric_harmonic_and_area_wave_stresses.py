"""Transport full physical shape loads across the attained movie and independently certify each accepted dyadic world."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import time
import numpy as np
from scipy.optimize import linprog
from flint import ctx
import joined_cap_and_cartesian_world as joint
from joined_parameter_identity import RUN,HASH

old=joint.old
early=joint.early
local=joint.local
OUT='time_dependent_whole_world_stresses_after_joining_the_attained_initial_gauss_caps_and_terminal_net.json'
PAR='selected_quintic_world_with_real_fixed_initial_normal_caps_after_whole_movie_harmonic_stress_fit.npz'


def recover(p):
    data,rec,a0,end,axes,cut,res,oldlaws,Y,prior,proof=joint.restore(p)
    report=json.loads((p/joint.OUT).read_text())
    if not report['finished'] or report['early_zip']!=joint.EARLY_ZIP or report['late_zip']!=joint.LATE_ZIP:raise ValueError('unclosed join')
    with np.load(p/joint.PAR,allow_pickle=False) as z:
        j=int(z['chosen']);j=1 if j<0 else j
        if not np.array_equal(z['axes'],axes) or not np.array_equal(z['old_cubic'],a0):raise ArithmeticError('unexpected physical initial field')
        a=z['normal_laws'][j].copy()
    if not all(10*x>3*y for _,x,y in report['signed'][j]):raise ArithmeticError('joint donor has insufficient marked displacement')
    return data,rec,a0,end,axes,cut,a,Y,report,j


def main(recover_world=recover, physical_parent=(RUN,HASH), field_mask=None, objective_weights=None, stress_sites=None):
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=190
    data,rec,a0,end,axes,cut,a,K,report,j0=recover_world(p)
    _,tk,den,ep,R,cap,guards,cells,nodes,scales,_=data;r=float(cap/10);nx,ny=K.shape[1:3]
    site=old.parent.core.parent.points
    def basis(q,d):return old.parent.core.parent.geom.Basis(q,nx,ny,d)
    def initial(q,b):
        T,N,DN=early.raw(K,tk,den,scales,nodes,b,0.)
        T+=np.tensordot(a0/early.UNIT,early.modes(N,DN,r),axes=1)
        return T+np.tensordot(a/local.UNIT,local.columns(N,DN,r,axes,cut),axes=1)
    def frame(net,t,b,b2):
        if t>=end:return np.interp(t,nodes,scales)/old.UNIT*b.jets(old.source_at(net,t,tk)/den)[:,1:3]
        T,N,DN=early.raw(net,tk,den,scales,nodes,b2,t);tap=early.taper(t,end)
        return T+tap*(np.tensordot(a0/early.UNIT,early.modes(N,DN,r),axes=1)+np.tensordot(a/local.UNIT,local.columns(N,DN,r,axes,cut),axes=1))
    marks=local.marked_values(local.mark_normals(K,den,guards),axes,cut)
    def endpoint(net):
        value,_,_=early.end_data(net,den,guards,ep,scales,cap);d=value(a0)
        sg=local.losses(marks,a,d['signed'])
        image=old.contraction.endpoint_prices(net,den,ep,guards)(int(scales[-1]))['image']
        return dict(signed=sg,image=image,valid=image[0]>0 and all(10*x>3*y for _,x,y in sg))
    shape=(39,43);q=site(shape,.437);b=basis(q,1);b2=basis(q,2);Ti=initial(q,b2)
    W=np.linalg.inv(np.linalg.cholesky(Ti@Ti.swapaxes(1,2)));modes=old.wave.half_lattice(5)
    h0=old.wave.Section(Ti.reshape(*shape,2,3),q,modes);hw=np.linalg.inv(np.linalg.cholesky(h0.h.H))
    coords=np.stack(np.meshgrid(np.arange(nx)/nx,np.arange(ny)/ny,indexing='ij'),axis=-1).reshape(-1,2)
    mask=field_mask(coords.reshape(nx,ny,2),ep,guards) if field_mask is not None else None
    bc=basis(coords,1)
    freq=(2*np.sin(np.pi*np.fft.fftfreq(nx))*nx)[:,None]**2+(2*np.sin(np.pi*np.fft.fftfreq(ny))*ny)[None,:]**2
    ids=np.unique(np.r_[0,np.searchsorted(tk,np.r_[.10,.19,.30,.42,.55,.65,.73,.8,.85,.9,.94,.965,.98,.991]),len(tk)-1]);knots=tk[ids]
    bank=[];intr=[];scale_rows=[]
    def adjoint(f):
        f=f.reshape(-1,2,3)
        return (b.b[1].T@f[:,0]+b.b[2].T@f[:,1]).reshape(nx,ny,3)
    def smooth(F,s):
        return np.fft.ifft2(np.fft.fft2(F,axes=(0,1))/(1+s*s*freq[:,:,None])**2,axes=(0,1)).real
    for idx,t in zip(ids,knots):
        if t<=.10:
            bank.append(np.zeros((10,nx,ny,3),dtype=np.float32));continue
        scale=np.interp(t,nodes,scales)/old.UNIT;C=K[idx].astype(float)/den
        T=scale*b.jets(C)[:,1:3];Z=W@T;e,U=np.linalg.eigh(Z@Z.swapaxes(1,2));forces=[]
        for side,sg in ((0,-1),(1,1)):
            v=U[:,:,side];u=np.einsum('pi,pij->pj',v,W);d=np.einsum('pi,pij->pj',v,Z);cost=sg*(e[:,side]-1);w=np.exp((cost-cost.max())/.035);w/=w.sum()
            forces.append(2*sg*w[:,None,None]*u[:,:,None]*d[:,None,:])
        h=old.wave.Section(T.reshape(*shape,2,3),q,modes);pr,alpha,_=old.wave.price(h,h0)
        ev,vec=np.linalg.eigh(hw@h.h.H@hw.T);v=hw.T@vec[:,-1];hf=h.h.forms@v
        he=h.h.energy_stress(hf,hf);hforce=2*he@h.h.tangent/(len(q)*ev[-1])
        wforce=h.gradient(alpha)
        # The (1,-1) scalar amplitude is invariant under harmonic translation.
        ell=np.flatnonzero(np.all(modes==[1,-1],axis=1)).item();z=h.wave[ell];zi=h0.wave[ell]
        alpha1=np.zeros(len(modes),complex)
        if abs(z)>1.e-12:alpha1[ell]=np.sign(abs(z)-abs(zi))*z.conjugate()/abs(z)
        forces.extend([hforce,wforce,h.gradient(alpha1)])
        Tctrl=bc.jets(C)[:,1:3];N=np.cross(Tctrl[:,0],Tctrl[:,1]);N=(N/np.linalg.norm(N,axis=1)[:,None]).reshape(nx,ny,3)
        fields=[]
        for f in forces:
            grad=adjoint(f);full=-smooth(grad,.040);full-=full.mean(axis=(0,1))
            normal=-smooth((smooth(grad,.034)*N).sum(axis=2)[:,:,None]*N,.024);normal-=normal.mean(axis=(0,1))
            for u0 in (full,normal):
                if mask is not None:u0=u0*mask[:,:,None]
                speed=max(nx*np.max(np.linalg.norm(u0-np.roll(u0,1,axis=0),axis=2)),ny*np.max(np.linalg.norm(u0-np.roll(u0,1,axis=1),axis=2)),1.e-15)
                fields.append(u0/speed*min(1.,max(0.,(t-.1)/.16)))
        bank.append(np.asarray(fields,dtype=np.float32))
        dT=np.asarray([scale*b.jets(f)[:,1:3] for f in fields])
        intrinsic=np.stack([hforce.reshape(-1,2,3),wforce.reshape(-1,2,3),forces[-1].reshape(-1,2,3)])
        intr.append([float(t),float(np.log(ev[-1])),float(pr['unsmoothed']),float(abs(abs(z)-abs(zi)))])
        scale_rows.append(np.einsum('kpij,mpij->km',intrinsic,dT))
    bank=np.asarray(bank)
    q0=np.unique(np.vstack([site((53,61),.343),site((47,53),.749),np.array(report['worst'])[1,j0,:,1:],np.array(report['worst'])[0,j0,:,1:]]),axis=0)
    if stress_sites is not None:q0=np.unique(np.vstack([q0,stress_sites(p)]),axis=0)
    B=basis(q0,1);G=basis(q0,2);w0=np.linalg.inv(np.linalg.cholesky((lambda z:z@z.swapaxes(1,2))(initial(q0,G))))
    def bank_at(t):
        k,z=old.parent.at(t,knots);return (1-z)*bank[k].astype(float)+z*bank[k+1].astype(float)
    rows=[];rhs=[];floor=.9997
    for t in np.unique(np.r_[knots[knots>.10],(knots[1:]+knots[:-1])/2,tk[-17::3],1.]):
        if t<=.10:continue
        s=np.interp(t,nodes,scales)/old.UNIT;C=old.source_at(K,t,tk)/den;V=bank_at(t)
        Z=w0@(s*B.jets(C)[:,1:3]);d=np.array([w0@(s*B.jets(v)[:,1:3]) for v in V]);e,U=np.linalg.eigh(Z@Z.swapaxes(1,2))
        for k,sg in ((0,-1),(1,1)):
            f=sg*(e[:,k]-1);ix=np.argsort(f)[-75:];v=U[ix,:,k]
            y=np.einsum('pi,pij->pj',v,Z[ix]);dy=np.einsum('pi,mpij->mpj',v,d[:,ix])
            dr=sg*2*np.einsum('pi,mpi->pm',y,dy);rows.extend(np.c_[dr,-np.ones(len(ix)),np.zeros((len(ix),3))]);rhs.extend(-f[ix])
        z=s*G.jets(C);fields=np.array([s*G.jets(v) for v in V]);dr,price=old.geometric_rows(z,fields,r)
        rows.extend(np.c_[dr,np.zeros((len(dr),4))]);rhs.extend(np.maximum(0.,floor-price))
    for values,der in zip(intr,scale_rows):
        for k in range(3):
            tail=np.zeros(4);tail[k+1]=-1.;rows.append(np.r_[der[k],tail]);rhs.append(-values[k+1])
    plans=[];history=[]
    weights=((.10,(0.,0.,0.)),(.12,(.6,.9,.4)),(.24,(1.2,1.8,.4)),(.30,(.3,1.2,.25))) if objective_weights is None else objective_weights
    for trust,w in weights:
        opt=linprog(np.r_[np.zeros(10),1.,w],A_ub=rows,b_ub=rhs,bounds=[(-trust,trust)]*10+[(0.,3.)]*4,method='highs')
        if not opt.success:raise ArithmeticError(opt.message)
        plans.append(opt.x[:10]);history.append(opt.x.tolist())
    def move(x,amp):
        V=np.tensordot(bank,x,axes=(1,0));Y=K.copy()
        for i,t in enumerate(tk):
            if t<=.1:continue
            k,z=old.parent.at(t,knots);Y[i]+=np.rint((amp*den)*((1-z)*V[k]+z*V[k+1])).astype(np.int64)
        if not np.array_equal(Y[:2],K[:2]) or int(np.max(abs(Y)))>=2**53:raise ArithmeticError('invalid unchanged supported collar')
        if mask is not None:early.stored.assert_anchors(K,Y,den,ep,guards)
        return Y
    pretime=np.unique(np.r_[knots,tk[::11],tk[-14:],(np.arange(57)+.253)/57]);ht0=np.unique(np.r_[knots[::2],1.])
    def pre(Y):
        l=np.inf;u=-l
        for t in pretime:
            Z=w0@frame(Y,t,B,G);e,v=old.contraction.generalized(Z);l=min(l,e.min());u=max(u,v.max())
        score=[]
        for t in ht0:
            J=frame(Y,t,b,b2);h=old.wave.Section(J.reshape(*shape,2,3),q,modes);ev=np.linalg.eigvalsh(hw@h.h.H@hw.T)
            score.append((np.log(ev[-1]),old.wave.price(h,h0)[0]['unsmoothed']))
        return [float(max(1-l,u-1)),*np.max(score,axis=0).tolist()]
    prior=pre(K);candidates=[];queue=[]
    for j,x in enumerate(plans):
        for amp in (1.,.5,.125,.03125):
            Y=move(x,amp);idx=len(candidates);f=pre(Y);row=dict(direction=j,fraction=amp,pre=f);candidates.append(row)
            if f[0]>=prior[0]-1.e-9:continue
            sg=endpoint(Y);row['endpoint']=sg
            if sg['valid']:queue.append((f[0]+.18*(f[1]-prior[1])+.20*(f[2]-prior[2]),idx))
    D=dict(finished=False,parent=physical_parent[0],parent_zip=physical_parent[1],initial_choice=j0,true_radius=report['radius'],true_D0=report['diameter'],exact_target='same complete tensor induced by the retained supported initial surface',pre=prior,modes=modes.tolist(),times=knots.tolist(),training=history,trial=candidates)
    def save():(o/OUT).write_text(json.dumps(D))
    save();np.savez_compressed(o/'transported_harmonic_and_two_sided_metric_stress_mode_parameters.npz',times=knots,bank=bank,plans=plans,denominator=den)
    stop=int(os.environ['BOUR_SCIENCE_START'])+306*60;accepted={}
    if queue:
        cover=old.base.repair.cover;cover.OUT=o;cover.DEN=den;cover.prove(K,ep,[],stop,{},lambda:None)
    for _,idx in sorted(queue):
        if time.time()>stop-35*60:break
        row=candidates[idx];Y=move(plans[row['direction']],row['fraction'])
        d=old.certify(K,Y,den,ep,cap,cells,scales,stop-30*60,o);row['tube']=d;save()
        if d['complete']:
            accepted[idx]=Y
            if len(accepted)>=2:break
    qf=np.unique(np.vstack([q0,site((79,83),.437),site((67,71),.719),site((59,61),.313)]),axis=0)
    bf=basis(qf,1);gf=basis(qf,2);xx=initial(qf,gf);white=np.linalg.inv(np.linalg.cholesky(xx@xx.swapaxes(1,2)))
    shape=(41,45);qh=site(shape,.473);bh=basis(qh,1);gh=basis(qh,2);hi0=old.wave.Section(initial(qh,gh).reshape(*shape,2,3),qh,modes)
    wh=np.linalg.inv(np.linalg.cholesky(hi0.h.H));prices={}
    ts=np.unique(np.r_[tk,nodes,(tk[1:]+tk[:-1])/2,(np.arange(181)+.341)/181,(np.arange(153)+.701)/153]);ht=set(np.r_[knots[::2],1.,tk[::17]])
    ts=np.unique(np.r_[ts,list(ht)])
    for idx,Y in {-1:K,**accepted}.items():
        l=np.inf;u=-l;where=[None,None];intrinsic=[]
        for t in ts:
            Z=white@frame(Y,t,bf,gf);lo,hi=old.contraction.generalized(Z);i=np.argmin(lo);j=np.argmax(hi)
            if lo[i]<l:l=float(lo[i]);where[0]=[float(t),*qf[i].tolist()]
            if hi[j]>u:u=float(hi[j]);where[1]=[float(t),*qf[j].tolist()]
            if t in ht:
                J=frame(Y,t,bh,gh);h=old.wave.Section(J.reshape(*shape,2,3),qh,modes);ev=np.linalg.eigvalsh(wh@h.h.H@wh.T)
                pr=old.wave.price(h,hi0)[0];m=np.flatnonzero(np.all(modes==[1,-1],axis=1)).item()
                intrinsic.append([float(t),float(np.log(ev[-1])),float(pr['unsmoothed']),float(abs(abs(h.wave[m])-abs(hi0.wave[m]))),float(h.h.area)])
        prices[idx]=dict(lower=l,upper=u,peak=max(1-l,u-1),worst=where,intrinsic=intrinsic)
        print('whole physical harmonic stress world',idx,l,u,np.max(np.asarray(intrinsic)[:,1:4],axis=0),flush=True)
    allowed=[i for i in accepted if prices[i]['peak']<prices[-1]['peak']-1.e-9]
    pick=min(allowed,key=lambda i:prices[i]['peak'],default=None)
    if pick is not None:np.savez_compressed(o/PAR,parent=physical_parent[0],zip=physical_parent[1],choice=pick,denominator=den,net=accepted[pick],knots=tk,scale_knots=nodes,scales=scales,initial_cap_coefficients=a,initial_cubic=a0)
    D.update(finished=True,selected=pick,grid=[len(ts),len(qf)],actual=prices);save()
    if pick is not None:print('retained new physical world on exactly the same supported initial tensor',pick,candidates[pick]['endpoint'],flush=True)


if __name__=='__main__':main()
