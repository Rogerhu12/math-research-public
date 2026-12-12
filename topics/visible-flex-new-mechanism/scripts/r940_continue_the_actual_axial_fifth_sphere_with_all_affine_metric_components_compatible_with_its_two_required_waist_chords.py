"""Continue the attained axial movie with the mirror-symmetric full metric of a global affine image."""
from pathlib import Path
import json

import numpy as np
from scipy.optimize import linprog

import r940_release_the_terminal_vertical_scale_of_the_fifth_sphere_and_test_its_full_metric_and_actual_tube as axial
import r940_test_all_terminal_affine_images_preserving_both_true_fifth_sphere_waist_chords_with_three_material_directions as separator

mid=axial.middle
secants=axial.secants
identity=np.array([1.,0.,1.,1.])


def restore(world,first,middle,axis,score):
    base,_,_,_=axial.restore(world,first,middle,score)
    obj=json.loads(Path(axis).read_text())
    def price(row):
        p=row['rows']
        return max(v['gram'] for v in p)+1.6*max(0.,max(max(v['focal'],v['ordinary'],v['cylinder']) for v in p)-1)+3*max(0.,max(v['all_angle_deficit'] for v in p))
    nonzero=[v for v in obj['independent'] if v['rows'] and v['rows'][-1]['t']==1. and
             np.max(abs(np.asarray(v['squared_scales'])-1.))>1e-9]
    if not nonzero:raise ValueError('a completed physically changed axial parent is required')
    chosen=min(nonzero,key=price)
    if not chosen['rows'] or chosen['rows'][-1]['t']!=1.:raise ValueError('complete actual axial world required')
    knots=np.array(chosen['knots']);c=np.array(chosen['squared_scales'])
    def shape(t,p):
        a,b=(np.interp(t,knots,col) for col in c.T)
        return base(t,p)*np.sqrt([a,a,b])
    return shape,obj,chosen


def row(v):
    return np.stack((v[...,0]**2,2*v[...,0]*v[...,1],v[...,1]**2,v[...,2]**2),axis=-1)


def matrix(p):
    xx,xy,yy,zz=p
    return np.array([[xx,xy,0.],[xy,yy,0.],[0.,0.,zz]])


def solve(z,ref,q,t,shape,r,aux,cap,waist,slack=None):
    T=z[:,1:3];T0=ref[:,1:3];W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));U=W@T
    N=aux['N'];ns=row(N)
    b=np.einsum('pki,pi->pk',z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2);B=W@b@W.swapaxes(1,2)
    X=z[:,0];ordered=aux['dscore'];i=np.flatnonzero(ordered>.53)
    j=aux['endpoint'][i];other=X[j%len(X)].copy();other[j>=len(X),2]*=-1
    d=other-X[i];dp=q[j%len(X)]-q[i];dp[:,1]=(dp[:,1]+.5)%1.-.5
    near=(j<len(X))&(np.linalg.norm(dp,axis=1)<3e-5)&(np.linalg.norm(dp,axis=1)>0.)
    if np.any(near):
        _,v=secants.integrated(shape,t,q[i[near]],dp[near],N[i[near]],r,8);d[near]=v
    den=np.linalg.norm(d,axis=1);good=den>0.;i=i[good];d=d[good]/den[good,None]
    rho=ordered[i]/cap
    A=list(np.c_[-row(d)+.5*rho[:,None]*ns[i],np.zeros(len(i))]);rhs=list(-.5*rho)
    def append(coeff,bound,slack=None):
        if slack is None:slack=np.zeros(len(coeff))
        A.extend(np.c_[coeff,slack]);rhs.extend(np.broadcast_to(bound,len(coeff)))
    hs=np.arange(16)*np.pi/16
    circle=np.column_stack((np.cos(hs),np.sin(hs),np.zeros(len(hs))))
    append(row(circle),1.95);append(-row(circle),-.48)
    eq=None;eqb=None
    if t==1.:
        h=np.stack((waist[0,0]-waist[2,0],waist[1,0]-waist[3,0]))
        if np.max(abs(h[:,2]))>2e-10:raise ValueError('the terminal protected material chords must be horizontal')
        h[:,2]=0.;lens=np.linalg.norm(h,axis=1);h/=lens[:,None]
        if slack is None:
            eq=np.c_[row(h),np.zeros(2)];eqb=np.ones(2)
        else:
            short,long=slack
            append(row(h[short:short+1]),(1+.003999/lens[short])**2)
            append(-row(h[long:long+1]),-(1-.499999/lens[long])**2)
    elif t==0.:return [*identity,0.]
    p=identity.copy();e=0.
    def active(v):
        k=min(13,len(v));return np.argpartition(v,-k)[-k:]
    for it in range(45):
        S=matrix(p);G=U@S@U.swapaxes(1,2);ev,ve=np.linalg.eigh(G)
        violation=max((ev[:,1]-1-e).max(),(1-ev[:,0]-e).max())
        for sg,k in ((1,1),(-1,0)):
            i=active(sg*ev[:,k]);v=np.einsum('pi,pij->pj',ve[i,:,k],U[i])
            append(sg*row(v),sg,-np.ones(len(i)))
        # The global reciprocal-normal scale is bounded by (1+n^T P n)/2.
        w=.5*(1+ns@p)
        for sg in (-1,1):
            val,vec=np.linalg.eigh(G-sg*(r/cap)*w[:,None,None]*B)
            violation=max(violation,-val[:,0].min());i=active(-val[:,0])
            u=vec[i,:,0];v=np.einsum('pi,pij->pj',u,U[i]);k=sg*(r/cap)*np.einsum('pi,pij,pj->p',u,B[i],u)
            append(-row(v)+.5*k[:,None]*ns[i],-.5*k)
        ev,V=np.linalg.eigh(S[:2,:2]);h=np.c_[V.T,np.zeros(2)]
        append(-row(h[:1]),-.48);append(row(h[1:]),1.95)
        violation=max(violation,.48-ev[0],ev[1]-1.95)
        if it and violation<5e-8:return [*p,float(e)]
        sol=linprog([0.,0.,0.,0.,1.],A_ub=A,b_ub=rhs,A_eq=eq,b_eq=eqb,
                    bounds=[(.48,1.95),(-.72,.72),(.48,1.95),(.48,1.95),(0.,None)],method='highs')
        if not sol.success:return None
        p=sol.x[:4].copy();e=sol.x[4]
    return None


def interpolate(t,knots,c):
    return np.asarray([np.interp(t,knots,col) for col in c.T])


def run(world,first,middle,axis,grid,cylinder,contact,r,folder,times,score):
    shape,parent,chosen=restore(world,first,middle,axis,score);folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    obj=dict(axial_parent=chosen['work_focal_cap'],working=[],independent=[]);dest=folder/'terminal-chord-preserving-complete-affine-metrics-of-the-actual-fifth-sphere.json'
    def save():
        tmp=dest.with_suffix('.partial');tmp.write_text(json.dumps(obj,separators=(',',':')));tmp.replace(dest)
    keys=('gram','focal','ordinary','cylinder','all_angle_deficit','hard_focal')
    hot=[max(chosen['rows'],key=lambda v:v[k]) for k in keys]
    knots=np.unique(np.r_[times,[v['t'] for v in hot],chosen['knots']])
    labels=[]
    for v in hot:
        p=v['material_feet'];labels.extend([*p[:4],p[5],*p[6]])
    q=secants.canonical(grid(18,39,.382,labels));base=shape(0.,q)
    waist_q=np.c_[np.zeros(4),np.arange(4)/4];wa=shape(1.,waist_q)
    Dcap=3225349463/1562500000
    initial_waist=shape(0.,waist_q)
    lengths=lambda z:np.linalg.norm(z[:2,0]-z[2:,0],axis=1)
    before=lengths(initial_waist);after=lengths(wa);short=int(np.argmax(before-after));long=int(np.argmax(after))
    slack=(short,long) if (short!=long and (before[short]-after[short])/2>.3*Dcap+.0025 and
                            (after[long]-Dcap)/2>.3094) else None
    obj['waist_bounds']=dict(initial=before.tolist(),terminal=after.tolist(),diameter_bound=Dcap,short=short,long=long,
                             certified_parent_slack_used=bool(slack is not None))
    obj['all_affine_terminal_floor']=separator.run(shape(1.,q),base,q,wa);save()
    print('ANY TWO AFFINE FIFTH-SHAPES AND ANY COMMON METRIC',obj['all_affine_terminal_floor']['independently_free_initial_and_terminal_affines'].get('common_metric_error_floor'),flush=True)
    print('FIFTH SPECTRAL FLOOR WITHOUT ANY ENDPOINT CHORD CONDITIONS',
          obj['all_affine_terminal_floor']['all_affines_without_macro_constraints'].get('uniform_error_floor'),flush=True)
    print('THREE ACTUAL DIRECTIONS AND ALL TERMINAL AFFINE METRICS',obj['all_affine_terminal_floor'].get('uniform_error_floor'),
          obj['all_affine_terminal_floor']['relaxed_all_affine_lp'],flush=True)
    caps=(1.,1.06,1.20,1.61,2.30);states=[[] for _ in caps];relaxed=[None for _ in caps]
    for t in knots:
        z=shape(float(t),q);pk,aux=secants.contact(z,base,r,cylinder(float(t),q),q,t,shape,contact)
        for i,cap in enumerate(caps):
            states[i].append(solve(z,base,q,t,shape,r,aux,cap,wa))
            if t==1. and slack is not None:relaxed[i]=solve(z,base,q,t,shape,r,aux,cap,wa,slack)
        obj['working'].append(dict(t=float(t),metric=[v[-1] for v in states],old=pk.tolist()));save()
    candidates=[(None,np.tile(identity,(len(knots),1)))]
    alternatives=list(zip(caps,states))+[(str(c)+'-slack',vs[:-1]+[last]) for c,vs,last in zip(caps,states,relaxed) if last is not None]
    for cap,vals in alternatives:
        if not any(v is not None for v in vals):continue
        co=np.asarray([identity if v is None else v[:4] for v in vals])
        if not any(abs(co-c).max()<1e-8 for _,c in candidates):candidates.append((cap,co))
    q=secants.canonical(grid(27,55,.625,labels));base=shape(0.,q)
    tt=np.unique(np.r_[knots,.41*knots[:-1]+.59*knots[1:],.79*knots[:-1]+.21*knots[1:]])
    rim=np.c_[np.zeros(544),np.arange(544)/544]
    for cap,co in candidates:obj['independent'].append(dict(focal_cap=cap,knots=knots.tolist(),symmetric_metric=co.tolist(),rows=[]))
    for t in tt:
        cache={}
        def actual(t0,p):
            if abs(float(t)-t0)>1e-12:raise ArithmeticError('incorrect actual physical time')
            key=(p.shape,np.ascontiguousarray(p).tobytes())
            if key not in cache:cache[key]=shape(t,p)
            return cache[key]
        for info,(_,co) in zip(obj['independent'],candidates):
            p=interpolate(t,knots,co);L=np.linalg.cholesky(matrix(p))
            def transform(t0,q0):
                return actual(t0,q0)@L
            z=transform(t,q);hard=mid.perimeter(transform(t,rim))
            zero=lambda zz:(0.,{'material':[0.,0.]})
            pk,aux=secants.contact(z,base,r,zero,q,t,transform,contact)
            cyl,i=mid.cylinder_ratio(z[:,0],aux['N'],hard,r);gap,h,k=mid.cylinder_test(z,aux['N'],hard,r)
            j=int(np.argmax(aux['dscore']));f=int(aux['endpoint'][j]);n=len(q)
            data=dict(t=float(t),gram=float(pk[0]),focal=float(pk[1]),ordinary=float(pk[2]),cylinder=cyl,
                      all_angle_deficit=gap,hard_focal=k,secants=aux['secants'],
                      material_feet=[q[np.argmax(aux['gram_error'])].tolist(),q[np.argmax(aux['focal'])].tolist(),
                                     q[j].tolist(),q[f%n].tolist(),bool(f>=n),q[i].tolist(),[q[u].tolist() for u in h]])
            if t==1.:
                check=transform(t,waist_q)
                data['terminal_chord_squared_errors']=[float(abs(np.sum((check[i,0]-check[i+2,0])**2)-np.sum((wa[i,0]-wa[i+2,0])**2))) for i in (0,1)]
                lens=lengths(check)
                data['terminal_marked_margin']=(before[short]-lens[short])/2-.3*Dcap
                data['terminal_unmarked_diameter_witness']=(lens[long]-Dcap)/2
                if str(info['focal_cap']).endswith('-slack'):
                    if lens[short]-after[short]>.004 or after[long]-lens[long]>.50:
                        raise ArithmeticError('lost a protected terminal macro margin')
                elif max(data['terminal_chord_squared_errors'])>1e-7:
                    raise ArithmeticError('lost a terminal horizontal displacement witness')
            info['rows'].append(data)
        save()
    for item in obj['independent']:
        print('INDEPENDENT COMPLETE FIFTH AFFINE GRAM WITH TWO CHORDS',item['focal_cap'],item['symmetric_metric'][-1],
              {k:max(v[k] for v in item['rows']) for k in keys},flush=True)
    return obj
