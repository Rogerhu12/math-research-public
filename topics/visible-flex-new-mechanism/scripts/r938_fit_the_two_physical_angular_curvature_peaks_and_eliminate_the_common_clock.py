"""Fit both physical angular peaks and the displaced common-metric peak from the actual line state."""
import argparse
import json
import math
import time
import traceback
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog, minimize_scalar

import r938_project_the_whole_common_clock_and_separate_directional_curvature_in_material_angle as proj

paid,base,aff,donor=proj.paid,proj.base,proj.aff,proj.donor
old,hard,prev,cap,native,mother=paid.old,paid.hard,paid.prev,paid.cap,paid.native,paid.mother
NORM,DOT,A,T=paid.NORM,paid.DOT,paid.A,paid.T
AXIS=np.array([1.,1.,.23])


def batch_geometry(models,dc):
    geometry=[]
    for m in models:
        j,pt=m.f.six(dc);d=j-m.f.base;dp=pt-m.f.pole
        D,Z=base.grid_jets(d,m.f.d['p'])
        mix=m.J@D.swapaxes(-1,-2);J1=m.J+D
        geometry.append(dict(jet=d,pole=dp,J1=J1,G1=base.gram(J1),
            L=m.G+mix+mix.swapaxes(-1,-2),W=m.W+Z-m.conn@D))
    return geometry


def phase_rows(models,g,target,weight,dc,maximum):
    groups={}
    for k,m in enumerate(models):
        for i,t in enumerate(m.f.t):groups.setdefault(float(t),[]).append((k,i))
    scores=[]
    for t,sites in groups.items():
        origins=[models[k].G[i] for k,i in sites]
        tops=[g[k]['G1'][i] for k,i in sites];lows=[g[k]['L'][i] for k,i in sites]
        offsets=np.cumsum([len(x) for x in origins])
        original=np.concatenate(origins);up=np.concatenate(tops);lo=np.concatenate(lows)
        gap,partner=aff.high_pair(original[None],up[None],((1+target)*lo)[None])
        k0=int(gap[0].argmax());k1=int(partner[0,k0])
        def tag(k):
            j=int(np.searchsorted(offsets,k,side='right'))
            return (*sites[j],int(k-(offsets[j-1] if j else 0)))
        scores.append((float(gap[0,k0]),tag(k0),tag(k1)))
    out=[]
    for gap,(k,i,u),(l,h,v) in sorted(scores,key=lambda x:-x[0])[:maximum]:
        m,n=models[k],models[l]
        M=g[l]['G1'][h,v]-(1+target)*g[k]['L'][i,u]
        _,vr=aff.eigend(M,m.G[i,u]);d=vr[:,-1]
        upper=n.f.row(h,v,base.cov_g(n.f.d['p'][h],d,d@g[l]['J1'][h,v]))
        lower=m.f.row(i,u,base.cov_g(m.f.d['p'][i],d,d@m.J[i,u]))
        slope=upper-(1+target)*lower
        out.append((gap/weight,(gap-slope@dc,slope,[],[],weight,'ordered phase')))
    return out


def profile_rows(m,g,dc,targets,weights,keep,limits):
    f=m.f;r=m.r;p=f.d['p'];D=g['J1']-m.J;Z=g['W'];C=aff.white(m.G)
    P=C@m.J;P1=C@g['J1'];dot=P@P1.swapaxes(-1,-2);S=(dot+dot.swapaxes(-1,-2))/2
    b=(P1@m.N[...,None])[...,0];zeta=m.tau/np.sqrt(1-m.tau**2)
    emin,V=np.linalg.eigh(S);mine=emin[...,0]
    # This is a sufficient local trust on the symmetric tangent map.
    for i,u in aff.picks(.6-mine,keep)[:keep]:
        v=V[i,u,:,0]@C[i,u];w=v@m.J[i,u];grad=-.5*f.row(i,u,base.cov_g(p[i],v,w))
        val=.6-mine[i,u]
        yield val,(val-grad@dc,grad,[],[],0.,'positive tangent map')
    violation=paid.dual_top(-zeta[...,None,None]*S,b/2)
    m.tilt_upper=float(violation.max())
    m.tilt_scaled_upper=float(np.max(violation/np.maximum(zeta,.001)))
    angle=np.arange(144)*2*np.pi/144
    ring=np.column_stack((np.cos(angle),np.sin(angle)))
    for i,u in aff.picks(violation,keep)[:keep]:
        z=zeta[i,u];sm=S[i,u];bi=b[i,u]
        vals=ring@bi-z*np.einsum('ij,jk,ik->i',ring,sm,ring)
        a=angle[np.argmax(vals)]
        def gap(phi):
            v=np.array([np.cos(phi),np.sin(phi)]);return v@bi-z*(v@sm@v)
        sol=minimize_scalar(lambda x:-gap(x),bounds=(a-.05,a+.05),method='bounded')
        v=np.array([np.cos(sol.x),np.sin(sol.x)])@C[i,u]
        val=gap(sol.x);co=np.zeros((6,3));n=m.N[i,u]-z*(v@m.J[i,u])
        co[1]=v[0]*n;co[2]=v[1]*n/p[i];grad=f.row(i,u,co)
        yield val/max(z,.001),(val-grad@dc,grad,[],[],0.,'normal tilt')
    rays,m.capped_upper,m.capped_lower=proj.cap_sites(Z,m.G,C,m.N,m.tau,targets[2],g['L'],keep=keep)
    for (i,u),angle,val in rays:
        v=np.array([np.cos(angle),np.sin(angle)])@C[i,u]
        cs=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);w=cs@Z[i,u]
        n=m.N[i,u];a=w@n;z=w-a*n;t=NORM(z);size=NORM(w);tau=m.tau[i,u]
        if t<=tau*size:normal=w/max(size,1e-100)
        else:normal=(1 if a>=0 else -1)*np.sqrt(1-tau*tau)*n+tau*z/t
        coeff=cs@m.conn[i,u]
        co=np.zeros((6,3));co[1]=-coeff[0]*normal;co[2]=-coeff[1]*normal/p[i]
        co[3]=cs[0]*normal;co[4]=cs[1]*normal/p[i];co[5]=cs[2]*normal/p[i]**2
        co-=targets[2]*base.cov_g(p[i],v,v@m.J[i,u]);grad=f.row(i,u,co)
        yield val/weights[2],(val-grad@dc,grad,[],[],weights[2],'normal curvature')
    X=m.j[0]+g['jet'][0];Y=(X-2*r*m.N)*AXIS;mag=NORM(Y)
    bounds=m.floor+m.gamma*mag+r*m.gamma**2-DOT(m.N,(X-r*m.N)*AXIS)
    for i,u in aff.picks(bounds,keep)[:keep]:
        co=np.zeros((6,3));co[0]=AXIS*(m.gamma[i,u]*Y[i,u]/max(mag[i,u],1e-100)-m.N[i,u])
        grad=f.row(i,u,co);val=bounds[i,u]
        yield val/.05,(val-grad@dc,grad,[],[],0.,'transverse flow')
    if np.any(dc):
        for j,field in enumerate(aff.trust_fields(f,g['jet'])):
            peaks=np.max(abs(field),axis=-1)-limits[j]
            for i,u in aff.picks(peaks,keep)[:4]:
                ax=int(abs(field[i,u]).argmax());sg=np.sign(field[i,u,ax])
                grad=f.row(i,u,aff.trust_cov(f,i,j,ax,sg))
                yield peaks[i,u]/limits[j],(-limits[j],grad,[],[],0.,'physical jet trust')
    # The polar chart is Cartesian. Both shape and metric are diagonal by reflection.
    q=np.array([m.pt[1,0,0,0],m.pt[2,0,0,1]]);dq=np.array([g['pole'][1,0,0,0],g['pole'][2,0,0,1]])
    val=q*q+2*q*dq;end=(q+dq)**2
    def pole_row(j,k,v):
        co=np.zeros((6,3));co[j,k]=v;return f.polar_row(co)
    for axis in (0,1):
        de=pole_row(1+axis,axis,2*(q[axis]+dq[axis]))
        for other in (0,1):
            dl=pole_row(1+other,other,2*q[other])
            for name,multA,multB,scale in [('pole metric',1-targets[0],1+targets[0],weights[0]*sum(q*q)),
                                          ('pole phase',1,1+targets[1],weights[1]*q[other]**2)]:
                gap=multA*end[axis]-multB*val[other];grad=multA*de-multB*dl
                yield gap/scale,(gap-grad@dc,grad,[],[],scale,name)
        for sg in (-1,1):
            k=3+2*axis;gap=sg*(m.pt[k,0,0,2]+g['pole'][k,0,0,2])-targets[2]*val[axis]
            grad=sg*pole_row(k,2,1)-targets[2]*pole_row(1+axis,axis,2*q[axis]);scale=weights[2]*q[axis]**2
            yield gap/scale,(gap-grad@dc,grad,[],[],scale,'pole curvature')
            slope=pole_row(1+axis,axis,sg)
            yield sg*dq[axis]/abs(q[axis])-.09,(-.09*abs(q[axis]),slope,[],[],0.,'pole orientation')
    gap=m.floor-.23*(m.pt[0,0,0,2]+g['pole'][0,0,0,2]-r);slope=pole_row(0,2,-.23)
    yield gap/.05,(gap-slope@dc,slope,[],[],0.,'pole flow')


def evaluate(models,dc,targets,weights,opt):
    g=batch_geometry(models,dc);keep=opt['peaks']
    mrows,h,metricmax,dualgap=proj.physical_metric(models,g,targets[0],weights[0],dc,keep)
    allrows=mrows+phase_rows(models,g,targets[1],weights[1],dc,keep)
    per=[]
    for m,v in zip(models,g,strict=True):
        allrows.extend(profile_rows(m,v,dc,targets,weights,keep,opt['jet_trust']))
        per.append([m.capped_lower/weights[2],m.capped_upper/weights[2],m.tilt_upper,m.tilt_scaled_upper])
    worst={}
    for val,row in allrows:
        w=row[-1];worst[w]=max(worst.get(w,-np.inf),val)
    worst['common metric']=metricmax;worst['normal curvature']=max(v[1] for v in per)
    worst['normal tilt']=max(v[3] for v in per)
    scores=[w for w in worst if any(z in w for z in ('metric','phase','curvature'))]
    return allrows,dict(worst=worst,soft=max(worst[w] for w in scores),
                        hard=max(worst[w] for w in worst if w not in scores),
                        cap_directional_bounds=per,clock_primal_dual_gap=dualgap)


def master(rows,c,net,opt):
    n=len(c);g=sparse.csr_matrix(np.asarray([r[1] for r in rows]))
    weight=np.array([r[4] for r in rows]);J=sparse.hstack((g,sparse.csr_matrix((len(rows),n)),-weight[:,None]))
    E=sparse.eye(n);zero=sparse.csr_matrix((n,1))
    ep=sparse.hstack((E,-E,zero));em=sparse.hstack((-E,-E,zero))
    F,d=net;M=sparse.hstack((F,sparse.csr_matrix((len(d),n+1))))
    bound=opt['coefficient_bound'];step=opt['step_bound']
    lb=np.r_[np.maximum(-step,-bound-c),np.zeros(n),-2.]
    ub=np.r_[np.minimum(step,bound-c),np.full(n,step),3.]
    obj=np.r_[np.zeros(n),np.full(n,opt['l1']/n),1.]
    rhs=np.r_[[-r[0] for r in rows],np.zeros(2*n),d,d]
    sol=linprog(obj,A_ub=sparse.vstack((J,ep,em,M,-M),format='csr'),b_ub=rhs,
        bounds=np.column_stack((lb,ub)),method='highs',options={'time_limit':opt['lp_seconds']})
    info=dict(success=bool(sol.success),status=int(sol.status),message=sol.message,rows=len(rows),shape_columns=n)
    if sol.success:info.update(additive_slack=float(sol.x[-1]),l1=float(abs(sol.x[:n]).sum()))
    return (sol.x[:n] if sol.success else None),info

def anchor_on(ctx,opt,coeff,t,nu):
    parent,ctrl,radial,oldr,four,steps,etas,plans,L,weights,blend=ctx
    u=2*np.pi*np.arange(nu)/nu
    j=native.replay(parent,ctrl,radial,oldr,four,steps,etas,t,nu,L)
    # Position evaluations only. The Cartesian pole is supplied from its
    # separate true chart when an observation layout is constructed.
    zero=np.zeros((6,1,1,3))
    d=dict(t=t,u=u,j=j)
    mid=donor.Family(d,zero,plans,L,blend)
    j,p=mid.six(weights)
    return aff.Affine(dict(t=t,u=u,j=j),p,L,opt).six(coeff)[0]


def independent(ctx,original,oldc,newopt,coef,t,nu,h):
    u=2*np.pi*np.arange(nu)/nu;L=ctx[8]
    def evaluate(tt):
        j=anchor_on(ctx,original,oldc,tt,nu)
        return aff.Affine(dict(t=tt,u=u,j=j),np.zeros((6,1,1,3)),L,newopt).six(coef)[0]
    J=evaluate(t);p=[evaluate(t+b*h)[0] for b in (-2,-1,1,2)]
    def d1(p,h):return (p[0]-8*p[1]+8*p[2]-p[3])/(12*h)
    def d2(p,x,h):return (-p[0]+16*p[1]-30*x+16*p[2]-p[3])/(12*h*h)
    def ang(x):return [np.roll(x,-j,axis=1) for j in (-2,-1,1,2)]
    dt=d1(p,h);du=2*np.pi/nu;x=J[0]
    actual=[dt,d1(ang(x),du),d2(p,x,h),d1(ang(dt),du),d2(ang(x),x,du)]
    return dict(n=nu,h=h,t=t,differences=[float(NORM(d-j).max()) for d,j in zip(actual,J[1:],strict=True)])


def run(args,cfg,out,doc,save):
    pre,src,early=prev.read_inputs(args,cfg)
    hold=cfg['convex'];oldfit=json.loads(old.checked(args.convex,hold['summary']).read_bytes())
    if (oldfit['status']!='complete' or oldfit['accepted']!=3 or oldfit['state']!=hold['state'] or
        [v['file'] for v in oldfit['held']]!=hold['maps'] or oldfit['source']!=cfg['returned']['state']):
        raise ValueError('Different accepted complete convex sphere')
    with np.load(old.checked(args.convex,hold['state']),allow_pickle=False) as z:
        weights=z['coefficients'].copy();r=float(z['radius']);L=float(z['L'])
        if (str(z['source'])!=cfg['returned']['state']['sha256'] or str(z['physical_plans'])!=cfg['returned']['plans']['sha256']
            or not np.array_equal(z['radial_breaks'],cfg['blend']['radial_breaks'])
            or not np.array_equal(z['angle_breaks'],cfg['blend']['angle_breaks'])
            or float(z['multiplier'])!=cfg['blend']['paid_multiplier']
            or float(z['spatial_amplitude'])!=cfg['blend']['spatial_amplitude']
            or float(z['donor_eta'])!=cfg['blend']['donor_eta'] or r!=.306
            or L!=float(np.nextafter(5*r,0.))):raise ValueError('Changed convex-position geometry')
    with np.load(old.checked(args.paid,cfg['returned']['plans']),allow_pickle=False) as z:plans=z['native_coefficients'].copy()
    with np.load(old.checked(args.returned,cfg['returned']['state']),allow_pickle=False) as z:
        steps=z['increments'].copy();etas=z['etas'].copy();four=z['old_four'].copy();oldr=float(z['original_radius'])
    with np.load(old.checked(args.hard,cfg['hard']['state']),allow_pickle=False) as z:radial=z['coefficients'].copy()
    with np.load(old.checked(args.cuts,cfg['cuts']['state']),allow_pickle=False) as z:ctrl=z['coefficients'].copy()
    room=oldfit['final_room']
    if room!=native.cap_room(oldr,r,[*etas,cfg['blend']['donor_eta']]):raise ValueError('changed global room')
    parent=cap.Canonical(src[-1],pre,early['held'][-1]['pole_cartesian_stretches'],early['held'][-1]['pole_shape'])
    context=(parent,ctrl,radial,oldr,four,steps,etas,plans,L,weights,cfg['blend'])
    PP=old.physical(pre,pre['j'],protected=True)
    flow=mother.Axial(np.array([0.,2.]),np.array([0.,.46]))
    pre['fmin']=float(native.test_flow(PP['X'],PP['N'],r,flow).min())
    pre['D_lower']=2*float(NORM(pre['j'][0]).max())
    pre['sigma_min']=float(DOT(PP['X'],PP['N']).min())
    pre['prefix_phase_upper']=2*7.712e-7/(1-7.712e-7)
    original=cfg['affine'];opt=cfg['refined'];pin=cfg['physical_return']
    receipt=json.loads(old.checked(args.line,pin['summary']).read_bytes())
    if (receipt['status']!='complete' or receipt['state']!=pin['state'] or not receipt['accepted'] or
        receipt['source']!=cfg['finite']['state'] or [q['file'] for q in receipt['held']]!=pin['maps'] or
        receipt['joint_clock_file']!=pin['clock']):
        raise ValueError('wrong completed physical line state')
    with np.load(old.checked(args.line,pin['state']),allow_pickle=False) as z:
        oldc=z['coefficients'].copy()
        if (str(z['parent'])!=cfg['finite']['state']['sha256'] or str(z['plan_hash'])!=pin['plan_sha256']
            or int(z['plan'])!=8 or float(z['fraction'])!=.37 or float(z['L'])!=L or float(z['radius'])!=r
            or not np.array_equal(z['radial_breaks'],original['radial_breaks'])
            or not np.array_equal(z['angle_breaks'],original['angle_breaks'])):raise ValueError('different real winner')
    if aff.true_room(room,L,oldc)!=receipt['room']:raise ValueError('different prior continuum ball')
    maps=[hard.read_map(args.line,key) for key in pin['maps']]
    physical_pole=donor.pole_chart(maps[-1])
    check=[]
    for i,identity in enumerate(hold['maps']):
        d=hard.read_map(args.convex,identity)
        if not all(np.array_equal(maps[i][tag],d[tag]) for tag in ('t','u','p')):
            raise ValueError('different true input tags')
        oldmap,pt=aff.Affine(d,donor.pole_chart(d),L,original).six(oldc)
        errors=[float(NORM(x-y).max()) for x,y in zip(oldmap,maps[i]['j'],strict=True)]
        errors.append(float(np.max(abs(pt-donor.pole_chart(maps[i])))))
        # A reconstructed Cartesian pole preserves only the sign-normalized
        # diagonal curvatures, stretches and its position, as fixed by symmetry.
        if max(errors)>2e-10:raise ArithmeticError('cannot reproduce the returned full sphere')
        check.append(errors)
    doc.update(source=pin['state'],source_ball=receipt['room'],reproduction=check,
        prior_positions_refitted=0,prior_directions_repeated=0,prior_Cauchy_runs=0);save()
    fine=maps[-1];landmarks=np.array(opt['additional_radial_landmarks']+
        [h['worst_common'][0] for h in receipt['held']]+[h['worst_curvature'][0] for h in receipt['held']])
    ii=set()
    for x in landmarks:
        ix=int(np.argmin(abs(fine['t']-x)))
        ii.update(range(max(0,ix-1),min(len(fine['t']),ix+2)))
    ii=np.array(sorted(ii));t=fine['t'][ii];nu=opt['additional_angle_count'];u=2*np.pi*np.arange(nu)/nu
    if nu%len(fine['u']):raise ValueError('non-nested additional material angles')
    high=anchor_on(context,original,oldc,t,nu)
    anchor_err=[float(NORM(value[:,::nu//len(fine['u'])]-oldvalue[ii]).max())
                for value,oldvalue in zip(high,fine['j'],strict=True)]
    if max(anchor_err)>3e-8:raise ArithmeticError('off-grid anchor changes coincident physical jets')
    extra=dict(t=t,u=u,p=fine['p'][ii],j=high)
    fs=[]
    for i,d in enumerate([*maps,extra]):
        d['vp']=np.gradient(d['p'],d['t'],edge_order=2)
        pt=physical_pole if i==3 else donor.pole_chart(d)
        fs.append(aff.Affine(d,pt,L,opt))
    c=np.zeros(fs[0].n);net=proj.physical_net(fs[0],opt)
    coords=np.unique(np.concatenate([f.t for f in fs]));field_room=receipt['room']
    def state():
        room=aff.true_room(field_room,L,c)
        doc['state']=old.save_npz(out/'two-peak-position-state.npz',coefficients=c,
            parent=pin['state']['sha256'],L=L,radius=r,radial_breaks=opt['radial_breaks'],
            angle_breaks=opt['angle_breaks'],D_upper_exact=room['D_upper_exact'])
        doc['room']=room;save()
    state()
    read,metrics,joint,clock=base.point_values(fs,c,r,pre)
    doc.update(initial=metrics,initial_joint=joint,initial_physical=read,prior_three=receipt['final'],
        extra_tags=t,extra_angle_count=nu,extra_nested_jet_error=anchor_err,
        geometry_columns=len(c),clock_columns_in_master=0,layouts=[[len(f.t),len(f.u)] for f in fs]);save()
    for it in range(opt['outer_updates']):
        before=metrics.copy();frac=opt['target_fraction']
        targets=[frac*before[0],frac*before[1],(1+frac*before[2])/r]
        weights=[before[0],before[1],before[2]/r]
        if min(weights)<=1e-9:break
        models=[base.Finite(f,c,r,metrics,None,opt) for f in fs]
        base.share(models,coords,len(c))
        st=dict(index=it,parent=doc['state'],before=before,targets=targets,masters=[],trials=[])
        doc['steps'].append(st);save()
        direction=np.zeros(len(c));rows=[];seen=set();pool=[]
        for repeat in range(opt['exchanges']+1):
            cuts,score=evaluate(models,direction,targets,weights,opt)
            if repeat:
                item=st['masters'][-1];item['all_site']=score;save()
                pool.append((score['soft']+max(0.,score['hard']),repeat-1,direction.copy()))
            if repeat==opt['exchanges'] or (repeat and max(score['hard'],score['soft'])<-.001):break
            bykind={}
            for result,row in cuts:
                kind=row[-1];bykind.setdefault(kind,[]).append((result,row))
            for group in bykind.values():
                for value,row in sorted(group,key=lambda x:-x[0])[:opt['rows_per_family']]:
                    if value<-.40 and group[0][1][4]==0:continue
                    batch=(row[0],row[1].tobytes(),row[4],row[5])
                    if batch not in seen:seen.add(batch);rows.append(row)
            nxt,lp=master(rows,c,net,opt)
            if nxt is None:st['stop']=lp;save();break
            if not np.any(nxt):st['stop']='zero master displacement';save();break
            key=old.save_npz(out/f'two-peak-master-{it}-{repeat}.npz',coefficients=nxt,
                parent=doc['state']['sha256'],target=targets)
            st['masters'].append(dict(file=key,lp=lp));save();direction=nxt
        if not pool:break
        chosen=[];best=None
        for _,k,step in sorted(pool,key=lambda v:v[0]):
            if not chosen or all(NORM(step-z[1])>.035*max(NORM(step),1e-14) for z in chosen):
                chosen.append((k,step))
            if len(chosen)>=opt['physical_directions']:break
        for k,step in chosen:
            for fraction in opt['fractions']:
                rec=dict(master=k,fraction=fraction);st['trials'].append(rec)
                try:
                    test=c+fraction*step;room=aff.true_room(field_room,L,test)
                    values,z,jm,h=base.point_values(fs,test,r,pre)
                    gain=float(np.min((before-z)/before));safe=min(x['flow'] for x in values)
                    rec.update(real=z,common_gain=gain,min_flow=safe,D_upper=room['D_upper'])
                    if gain>opt['strict_gain'] and safe>opt['flow_floor'] and room['D_upper']<10*r and (best is None or gain>best[0]):
                        best=(gain,k,fraction,test,values,z,jm,h)
                        st['provisional']=old.save_npz(out/f'two-peak-provisional-{it}.npz',coefficients=test,
                            parent=doc['state']['sha256'],master=k,fraction=fraction)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:rec['error']=repr(exc)
                save()
        if best is None:st['accepted']=False;save();break
        gain,k,fraction,c,read,metrics,joint,clock=best
        st.update(accepted=True,chosen_master=k,fraction=fraction,gain=gain,after=metrics)
        doc['accepted']+=1;state()
    doc.update(final=metrics,joint=joint,per_layout=read)
    doc['shared_metric']=old.save_npz(out/'two-peak-common-latitude-metric.npz',t=clock[:,0],
        clock_squared=clock[:,1],normalized_angular_entry=clock[:,2]);save()
    for i,f in enumerate(fs):
        j,pt=f.six(c);q=donor.read_pole(pt);o=cap.optimum(prev.jmetric(f.d,j)['g'])
        detail=dict(read[i])
        if i<3:
            deep,_=native.evaluate(f.d,pre,j,pt,r,flow,True);detail['chord']=deep['chord']
        detail['file']=old.save_npz(out/f'two-peak-position-{i}.npz',t=f.t,u=f.u,p=f.d['p'][None],
            X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5],pole=q['pole'],pole_shape=q['pk'],
            pole_cartesian_stretches=q['stretch'],clock_squared=o['a'],radius_squared=o['b']*f.d['p']**2)
        doc['held'].append(detail);save()
    if doc['accepted']:
        ts=np.unique(np.r_[landmarks,[v['worst_curvature'][0] for v in read],[v['worst_common'][0] for v in read]])
        for n,h in opt['independent']:
            doc['checks'].append(independent(context,original,oldc,opt,c,ts,n,h));save()
    doc['status']='complete';save()


def main():
    parser=argparse.ArgumentParser()
    for key in ('config','parent','normal','cuts','hard','paid','returned','convex','line','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tick=time.perf_counter_ns();doc=dict(status='entered',accepted=0,steps=[],held=[],checks=[],
        continuous_metric_or_normal_tube_on_the_complete_position=False)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tick
        path=out/'summary.json';tmp=path.with_suffix('.tmp')
        tmp.write_text(json.dumps(doc,allow_nan=False,default=donor.arrjson)+'\n');tmp.replace(path)
    save()
    try:run(a,cfg,out,doc,save)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
