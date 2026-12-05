"""Change the actual open disk cut out of each spindle donor, preserving its marked pole and round metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.special import ellipeinc, ellipkinc
from scipy.spatial.transform import Rotation, RotationSpline

import r939_rotate_the_whole_upper_spindle_disk_about_its_true_material_pole_and_use_the_coupled_period_flows_to_choose_a_spatial_pose as parent
import r939_prescribe_only_the_pole_separation_and_eliminate_interior_velocities_for_two_freely_moving_spindle_caps as polar

Jet=polar.Jet
lib=parent.lib
design=parent.des
rotor=parent.cycles.rotor


class Donors:
    def __init__(self,cfg):
        self.cap=polar.CapData()
        self.history=design.arrays('native/free-polar-pose-path.npz')
        self.initial=design.arrays('native/moving-initial-and-velocity.npz')['cap']
        self.rn=RotationSpline(self.history['times'],Rotation.from_matrix(self.history['northern_frames']))
        self.gap=cfg['terminal_pole_gap']
        self.join=cfg['design_join_end']
        self.flat=self.cap.inner+.002
        self.verified=self.cap.inner-.004
        self.saturation=cfg['tilt_saturation']
        self.width=cfg['tilt_width']
        self.ids=(0,1)

    def parameters(self,t):
        pb=design.clock_sample(t,self.history['clock'],self.history['pose'])
        Rb=Rotation.from_rotvec(pb[2:5])*self.rn(t)
        if t<self.join:
            x=t/self.join
            q=x**3*(10+x*(-15+6*x))
            pa=t*(self.gap-self.cap.ell)*self.initial
            Ra=Rotation.from_rotvec(pa[2:5])*self.rn(0.)
            Rb=Rotation.from_rotvec(q*(Rb*Ra.inv()).as_rotvec())*Ra
            pb=(1-q)*pa+q*pb
        return [(self.cap.h[0]+pb[5],self.cap.spin[0]),
                (self.cap.h[1]+pb[6],Rb.as_matrix()@self.cap.spin[1])]

    def cap_data(self,s,u,t):
        data=[]
        for i,(h,R) in enumerate(self.parameters(t)):
            side=2*i-1
            theta=(self.cap.pole-side*s)/self.cap.S
            ids=np.flatnonzero(theta<self.flat+self.width)
            th=theta[ids];extra=np.maximum(th-self.flat,0.)
            y=np.tanh(extra/self.saturation)
            eff=np.where(th<=self.flat,th,self.flat+self.saturation*y)
            first=-side*(1-y**2)/self.cap.S
            second=-2*y*(1-y*y)/(self.saturation*self.cap.S**2)
            radial=Jet(eff,first,0.,second)
            angle=Jet(side*u[ids]-self.cap.phase[i],0.,side)
            sd,cd=radial.sin(),radial.cos()
            unit=(sd*angle.cos(),sd*angle.sin(),cd)
            gate=polar.radial_gate(th,side,self.cap.S,self.flat,self.flat+self.width)
            weight=Jet.array(gate)
            b=1-weight
            ray=np.array([0.,0.,1.])
            old=spindle(self.cap.S,h,unit)[0]
            data.append(dict(ids=ids,side=side,h=float(h),R=R,unit=unit,gate=weight,bubble=b,
                             old=old,theta=th,ray=ray))
        return data

    def apply(self,Y,N,data,x):
        Z=Y.copy();norm=N.copy()
        for i,d in enumerate(data):
            a,b=x[i,0];f,g=x[i,1]
            if not np.any(x[i]):continue
            aa=a+f*d['bubble'];bb=b+g*d['bubble']
            ray=tilt(d['unit'],aa,bb)
            q,_=spindle(self.cap.S,d['h'],ray)
            pole_ray=tilt((Jet(0.),Jet(0.),Jet(1.)),Jet(a),Jet(b))
            pole,nn=spindle(self.cap.S,d['h'],pole_ray)
            # The moving circle centre is measured in the same donor coordinates as its time-dependent pole.
            q[0]-=pole[0];delta=(q-d['old'])@d['R'].T
            Z[:,d['ids']]+=polar.multiply(d['gate'].a,delta)
            sign=1. if N[i]@d['R'][:,2]>=0. else -1.
            norm[i]=sign*d['R']@nn
        return Z,norm


def tilt(v,alpha,beta):
    a=alpha.cos();b=alpha.sin();c=beta.cos();d=beta.sin()
    # R_y(beta) R_x(alpha), acting on the round material sphere.
    x,y,z=v
    yp=a*y-b*z
    zp=b*y+a*z
    return c*x+d*zp,yp,-d*x+c*zp


def spindle(S,h,v):
    x,y,z=v
    if np.any(z.a[0]<=0) or np.any(abs(h*x.a[0])>=.9999):
        raise ValueError('the moved full spindle cap left the regular donor chart')
    eta=x.asin();w=(y/z).atan()/h
    sn=x.a[0];cs=np.sqrt(1-sn*sn);m=h*h;den=np.sqrt(1-m*sn*sn)
    if h<=1.:
        value=ellipeinc(eta.a[0],m)
    else:
        beta=np.arcsin(h*sn)
        value=h*ellipeinc(beta,1/m)+(1-m)*ellipkinc(beta,1/m)/h
    L=eta.chain(value,den,-m*sn*cs/den)
    q=np.stack(((S*L).a,(S*h*eta.cos()*w.sin()).a,(S*h*(eta.cos()*w.cos()-1)).a),axis=-1)
    n=np.stack((h*sn,den*np.sin(w.a[0]),den*np.cos(w.a[0])),axis=-1)
    return q,n


def time_vector(t,x):
    return np.einsum('i,ijkm->jkm',parent.lie.temporal(t),x.reshape(3,2,2,2))


def attach(frame,donors):
    frame['caps']=donors.cap_data(frame['s'],frame['u'],frame['t'])
    return frame


def capture(z,it,donors,cfg):
    f=parent.select(z,it,cfg)
    # Use precisely the same material indices selected by the six groups of geometric rows.
    row=parent.lie.repair.frame(z,it,cfg);m=cfg['pose_spatial_witnesses']
    n=len(row['K']);src=np.argsort(row['gap'])[-m:];dst=row['opp'][src]
    ids=np.unique(np.r_[np.argsort(row['rate'][:,1])[-m:],np.argsort(row['rate'][:,0])[:m],
                np.argsort(row['K'][:,1])[-m:],np.argsort(row['K'][:,0])[:m],src[src<n],dst[dst<n]])
    if not np.array_equal(z['s'][ids],f['s']) or not np.array_equal(z['jets'][it][:,ids],f['Y']):
        raise ArithmeticError('material witness mismatched the archived geometry')
    f['u']=z['u'][ids]
    return attach(f,donors)


def measured(f,x,donors,cfg):
    z,n=donors.apply(f['Y'],f['norm'],f['caps'],time_vector(f['t'],x))
    P=lib.cap.tangent(z)@f['C'];values=np.linalg.eigvalsh(parent.lie.tr(P)@P)
    K,_,_,_,normal=lib.md.core.prev.shape.principal(z)
    X=np.vstack((z[0],f['pole']));N=np.vstack((normal,n))
    i,j,k,l,ii,jj=f['maps'];r=cfg['radius']
    balls=2*r-np.linalg.norm(X[ii]+r*N[ii]-X[jj]+r*N[jj],axis=1)
    return np.r_[values[i,1]-1,1-values[j,0],K[k,1],-K[l,0],balls]


def updated_form(f,x,donors):
    Y=f['Y']
    Z,_=donors.apply(Y,f['norm'],f['caps'],time_vector(f['t'],x))
    Q=rotor.polar(Y,Z)
    dQ=[]
    for idx in ((3,4),(4,5)):
        y=Y.astype(complex);z=Z.astype(complex)
        y[1:3]+=1e-25j*Y[list(idx)];z[1:3]+=1e-25j*Z[list(idx)]
        dQ.append(rotor.polar(y,z).imag*1e25)
    A=np.einsum('nij,nbj->nbi',Q,f['A'])
    D=np.einsum('nij,nabj->nabi',Q,f['D'])+np.einsum('anij,nbj->nabi',np.stack(dQ),f['A'])
    delta=Z[0]-Y[0];r=f['right'];l=f['left']
    edge=rotor.edge(f,A-f['A'],D-f['D'],l,r,False)[0]
    return dict(A=A,D=D,a=f['a']+(edge-delta[r]+delta[l])/f['length'][:,None])


def whole(z,x,donors):
    jets=[];normals=[];recovery=np.zeros(6);hard_metric=0.;moved=0.
    for it,t in enumerate(z['times']):
        caps=donors.cap_data(z['s'],z['u'],t)
        base=z['jets'][it]
        for i,d in enumerate(caps):
            hv=d['theta']<donors.verified
            if not np.any(hv):raise ValueError('empty open cap sample')
            actual=base[:,d['ids'][hv]].copy()
            actual[0]-=z['poles'][it,i]
            expected=d['old'][:,hv]@d['R'].T
            recovery=np.maximum(recovery,abs(actual-expected).max(axis=(1,2)))
        if recovery.max()>2.e-6:
            raise ArithmeticError(f'archived open-cap two-jet mismatch at time {t}, true theta<{donors.verified}: {recovery}')
        Z,N=donors.apply(base,z['pole_normals'][it],caps,time_vector(t,x))
        for d in caps:
            idx=d['ids'][d['theta']<donors.verified]
            p=lib.cap.tangent(Z[:,idx]);p0=lib.cap.tangent(base[:,idx])
            hard_metric=max(hard_metric,float(abs(parent.lie.tr(p)@p-parent.lie.tr(p0)@p0).max()))
            moved=max(moved,float(np.linalg.norm(Z[0,idx]-base[0,idx],axis=1).max()))
        jets.append(Z);normals.append(N)
    new={**z,'jets':np.stack(jets),'pole_normals':np.stack(normals)}
    return new,dict(recovery=recovery.tolist(),hard_gram=hard_metric,hard_position_change=moved)


def run(cfg,out):
    donors=Donors(cfg);zs=[];groups=[];frames=[]
    info=dict(parent=47540045443,independent_layouts=[3,4],donor_recovery=[],trials=[],certified=[])
    def save():(out/'summary.json').write_text(json.dumps(info,indent=2)+'\n')
    with open('partial/summary.json') as fh:partial=json.load(fh)['donor_recovery']
    info['previous_full_layout_recoveries']=partial
    info['protected_true_disk_angle']=donors.verified
    info['analytic_donor_extension_angle']=donors.flat
    for i in range(5):
        z=design.arrays(f'direct/direct-common-metric-physical-{i}.npz');z['whiten']=design.whiten(z['jets'][0])
        if i<len(partial):check={**partial[i],'restored_from':47542419497}
        else:_,check=whole(z,np.zeros(24),donors)
        info['donor_recovery'].append(check);save()
        print('TRUE_CAP_PARAMETER_RECOVERY',i,json.dumps(check),flush=True)
        zs.append(z)
        with np.load(f'periods/anchored-period-physical-spindle-{i}.npz') as tab:old={'jets':tab['jets']}
        graphs=[]
        for it in parent.lie.select_times(z,cfg['rotation_times']):
            g=parent.collect_graph(z,i,it,old)
            g['norm']=z['pole_normals'][it]
            graphs.append(attach(g,donors))
        groups.append(graphs)
        if i<3:
            frames.extend(capture(z,it,donors,cfg) for it in parent.lie.select_times(z,cfg['cap_pose_times']))
    bas=parent.physical(zs,cfg)
    def brief(v):return {k:v[k] for k in ('e','k','ball','k0')}
    info['old']=[brief(v) for v in bas]
    m=cfg['pose_spatial_witnesses'];base=parent.lie.repair.compact(bas[:3])
    goal=np.r_[np.full(2*m,.075),np.full(2*m,1/cfg['radius']),np.zeros(m)]
    scale=np.r_[np.full(2*m,max(base['e']-.075,.01)),np.full(2*m,max(base['k']-1/cfg['radius'],.015)),
                np.full(m,max(base['ball'],.001))]
    fit=sum(groups[:3],[]);g0=max(g['cost_bounds'][1] for g in fit)
    def rows(x):
        return np.r_[[parent.pairing(g,updated_form(g,x,donors))/g0 for g in fit],
              np.concatenate([(measured(f,x,donors,cfg)-goal)/scale for f in frames])]
    zero=np.zeros(24);v=rows(zero);ep=cfg['pose_fd_interval']
    M=np.stack([(rows(ep*e)-rows(-ep*e))/(2*ep) for e in np.eye(24)],axis=1)
    limit=np.tile([cfg['tilt_box']]*2+[cfg['tilt_extension_box']]*2,6)
    sol=linprog(np.r_[zero,1.],A_ub=np.column_stack((M,-np.ones(len(v)))),b_ub=-v,
                 bounds=[(-b,b) for b in limit]+[(0,None)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    # Retain a substantial new cap displacement even if the minimax direction is degenerate.
    span=M[:len(fit)];w=v[:len(fit)]
    coupled=-np.linalg.solve(span.T@span+.04*np.eye(24),span.T@w)
    coupled/=max(1.,np.max(abs(coupled)/limit))
    directions={'joint':sol.x[:-1],'period':coupled}
    specimen=np.zeros((3,2,2,2));specimen[0,0,0]=[.022,-.017];specimen[0,1,0]=[-.019,.024]
    directions['two_offset_disks']=specimen.ravel()
    np.savez_compressed(out/'new-material-donor-rows.npz',matrix=M,values=v,limits=limit,**directions)
    info['row_rank']=int(np.linalg.matrix_rank(M));info['flow_rank']=int(np.linalg.matrix_rank(span));info['lp']=float(sol.fun);save()
    candidates=[]
    for name,d in directions.items():
        if np.linalg.norm(d)<1e-10:continue
        for a in (cfg['tilt_scales'] if name!='two_offset_disks' else [1.]):
            x=a*d
            worlds=[whole(z,x,donors) for z in zs[:3]];qs=parent.physical([z for z,h in worlds],cfg)
            v0=parent.lie.repair.compact(qs);g1=max(parent.pairing(g,updated_form(g,x,donors)) for g in fit)
            row=dict(name=name,amplitude=a,hard_change=max(h['hard_position_change'] for z,h in worlds),
                hard_gram=max(h['hard_gram'] for z,h in worlds),flow_projection=g1,geometry=v0)
            merit=v0['e']-base['e']+.15*(v0['k']-base['k'])+2*(v0['ball']-base['ball'])+.08*(g1-g0)
            info['trials'].append(row);candidates.append((merit,row,x));save()
            if name=='two_offset_disks':
                z,h=worlds[0];np.savez_compressed(out/'prescribed-offset-material-caps.npz',**{k:v for k,v in z.items() if k!='whiten'},coef=x)
    order=sorted(candidates,key=lambda c:c[0]);winners=[order[0]]
    other=next((a for a in order if a[1]['name']!=order[0][1]['name']),None)
    if other is not None:winners.append(other)
    for k,(merit,row,x) in enumerate(winners):
        worlds=[whole(z,x,donors) for z in zs];qs=parent.physical([z for z,h in worlds],cfg)
        sub=out/f'offset-world-{k}';sub.mkdir(exist_ok=True)
        for i,(z,h) in enumerate(worlds):
            np.savez_compressed(sub/f'new-spindle-{i}.npz',**{key:v for key,v in z.items() if key!='whiten'},coef=x)
        results=[]
        for i,gs in enumerate(groups):
            group=[]
            for g in gs:
                p=updated_form(g,x,donors);fn=sub/f'actual-dual-coframe-{i}-{g["it"]}.npz'
                np.savez_compressed(fn,**{j:g[j] for j in ('ids','t','left','right','length','fixed','eta')},A=p['A'],D=p['D'],normalized=p['a'])
                rec=parent.verify.solve(fn,sub,cfg);group.append(rec)
            results.append(group)
        ans=dict(name=row['name'],amplitude=row['amplitude'],geometry=[brief(q) for q in qs],checks=[h for z,h in worlds],
             vector_work=max(r['upper'] for rs in results[:3] for r in rs),vector_independent=[max(r['upper'] for r in a) for a in results[3:]],
             vector_certificates=results,merit=merit)
        ans['admitted']=bool(all(q['e']<=b['e']+1e-8 and q['k']<=b['k']+.0006 and q['ball']<=b['ball']+.000018 for q,b in zip(qs,bas)) and ans['vector_work']<=g0+4e-6)
        info['certified'].append(ans);save()
        print('OFFSET_DONOR_WHOLE',json.dumps({k:v for k,v in ans.items() if k!='vector_certificates'}),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))