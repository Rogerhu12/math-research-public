"""Fit three complete surfaces to one clamped radial metric after making the initial spindle fit the physical width."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r939_change_the_entire_registered_annulus_and_both_polar_disks_through_three_genuinely_different_waists as moving
import r939_develop_the_analytic_support_waist_and_bending_spherical_caps_and_read_all_original_material_derivatives_on_the_entire_shoulder as analytic

parent=moving.parent
G=moving.G
PER=2*np.pi


def smooth_length(s,maximum):
    """Increasing C2 physical distance, equal to s on an open interval and constant beyond the turn."""
    lo=.15*maximum
    width=2*(maximum-lo)
    v=(s.a[0]-lo)/width
    z=np.clip(v,0.,1.)
    value=lo+width*(z-2.5*z**4+3*z**5-z**6)
    value=np.where(v<0,s.a[0],value)
    d=1-z**3*(10+z*(-15+6*z))
    dd=-30*z**2*(1-z)**2/width
    return s.chain(value,d,dd)


def limit_radius(W,r,cut):
    parts=[G.Jet.array(W[:,:,i]) for i in range(3)]
    s=sum(p*p for p in parts);d=np.sqrt(s.a[0]);radius=s.chain(d,.5/d,-.25/d**3)
    z=np.maximum(d-cut,0.)/(r-cut);b=1+z*z
    cap=radius.chain(np.where(d>cut,cut+(r-cut)*z/np.sqrt(b),d),
          np.where(d>cut,b**-1.5,1.),np.where(d>cut,-3*z*b**-2.5/(r-cut),0.))/radius
    return np.stack([(p*cap).a for p in parts],axis=-1)


class NarrowLeg:
    """Replace the entire physical y coordinate by a convex interpolation of the two continued real sections."""
    def __init__(self,core,rim,S,h,H,alpha,tau,fit):
        self.S=S;self.h=h;self.H=H;self.alpha=alpha;self.rim=rim;self.L=core.L
        self.raw=moving.RestoredLeg(core,rim,S,h,H,alpha,2.,fit)
        self.fit=fit

    def field(self,x,u):
        W,gate=self.raw.field(x,u)
        xj=G.Jet(x,1.,0.);uj=G.Jet(u,0.,1.)
        left=smooth_length(self.L*xj,self.fit['lower_distance'])
        right=smooth_length(self.L*(1-xj),self.fit['upper_distance'])
        r=self.rim.at(u)[:,:,:,1]
        zero=0*x
        left_y=0*xj
        for j in (0,1,2):
            q=G.Jet.array(np.stack((r[j,0],zero,r[j,1],zero,zero,r[j,2])))
            weight=(1+0*xj,left,.5*left*left)[j]
            left_y=left_y+q*weight
        right_field=G.cap_six(self.S,self.h,self.H,self.alpha+right.a[0]/self.S,u)
        right_y=G.Jet.array(moving.pulled(right_field[:,:,1],(-right).a,uj.a))
        a,b=self.fit['interpolation_interval']
        w=G.smooth(G.clipjet((xj-a)/(b-a),0.,1.))
        W[:,:,1]=((1-w)*left_y+w*right_y).a
        return limit_radius(W,self.fit['containing_radius'],self.fit['ball_identity']),gate


class JointClock:
    def __init__(self,base,opts,spec):
        a,b=spec['metric_interval'];t=np.r_[[a]*6,spec['metric_knots'],[b]*6]
        self.spline=BSpline(t,np.eye(len(t)-6)[:,3:-3],5,extrapolate=False)
        self.n=self.spline.c.shape[1];self.controls=np.zeros((2,self.n))
        self.base=base;self.opt=opts;self.L=opts['bridge_length']
        b,h,q,H=opts['cap'];self.S=b/h;self.alpha=h*q

    def basis(self,x):return np.nan_to_num(self.spline(x),nan=0.)

    def scale(self,x):
        v=1+self.basis(x)@self.controls.T
        p,_=parent.clock_values(self.base,self.S,self.alpha,self.L,x)
        if np.any(v<=0):raise ValueError('Nonpositive reference')
        return np.stack((self.L*np.sqrt(v[:,0]),p*np.sqrt(v[:,1])),axis=1)


class Surface(moving.Family):
    def world(self,q,u,c,linear):
        X,gate=self.leg.field(q,u)
        z=self.basis(q,u,0);r=self.R;d=self.fit['width_at_start']+self.fit['width_slope']*self.tau
        m=-sum(moving.product(X[:,:,k],X[:,:,k]) for k in range(3))/(2*r)
        m[0]+=r/2
        wy=-moving.product(X[:,:,1],X[:,:,1])/d**2;wy[0]+=1.
        velocity=[moving.product(m,X[:,:,0])/r,moving.product(moving.product(m,X[:,:,1]),wy)/r,m]
        W=X.copy();cols=[] if linear else None
        for k,v in enumerate(velocity):
            W[:,:,k]+=moving.product(v,z@c[self.sections[k]])
            if linear:cols.append(moving.product(v[:,:,None],z))
        return W,cols,gate

    def metric(self,x,u,c,linear):
        out=self.material(x,u,c,linear);W=out[0];sc=self.ref.scale(x)
        T=W[1:3].transpose(1,0,2)/sc[:,:,None];mat=T@T.transpose(0,2,1)
        eig,V=np.linalg.eigh(mat)
        if eig.min()<=0:raise ArithmeticError('Singular material chart')
        if not linear:return np.log(eig),W,out[1]
        dT=out[2].transpose(1,0,2,3)/sc[:,:,None,None]
        rays=np.einsum('nri,nrd->nid',V,T)
        J=2*np.einsum('nid,nri,nrdk->nik',rays,V,dT)/eig[:,:,None]
        return np.log(eig),W,out[1],J


def matrices(model,c,x,u):
    vals=[]
    for i in range(0,len(x),1100):
        sl=slice(i,i+1100)
        W,_=model.material(x[sl],u[sl],c)
        L=model.ref.L;p,_=parent.clock_values(model.clock,model.ref.S,model.ref.alpha,L,x[sl])
        T=W[1:3].transpose(1,0,2)/np.stack((np.full_like(p,L),p),axis=1)[:,:,None]
        vals.append(T@T.transpose(0,2,1))
    return np.concatenate(vals)


def metric_step(clock,surfaces,fit):
    """Exchange exact eigenvector cuts for both diagonal factors and every material time on both layouts."""
    xx=[];gg=[]
    for f,controls,_,_ in surfaces:
        for j,grid in enumerate(fit['metric_grids']):
            x,u=moving.grid(*grid,j,fit['extra_stations'])
            xx.append(x);gg.append(matrices(f,controls,x,u+f.tau*PER/4))
    x=np.concatenate(xx);g=np.concatenate(gg);basis=clock.basis(x);n=clock.n
    old=clock.controls.copy()

    def measured(c):
        d=1+basis@c.T
        scaled=g/np.sqrt(d[:,:,None]*d[:,None,:])
        e=np.linalg.eigvalsh(scaled)
        return max(float(e.max()),float(1/e.min())),float(abs(e-1).max())

    def attempt(limit,start):
        # Each stored inequality is lower/upper in the matrix sense at one specific angular/radial point.
        rows=[];rhs=[];c=start.copy()
        for k,maxder in ((1,fit['metric_first_derivative']),(2,fit['metric_second_derivative'])):
            pol=clock.spline.derivative(k)
            m=len(pol.t)-pol.k-1
            for vec in pol.c[:m]:
                for a in (0,1):
                    z=np.zeros((2,n));z[a]=vec
                    rows.extend((z.ravel(),-z.ravel()));rhs.extend((maxder,maxder))
        for it in range(fit['metric_exchanges']):
            v=1+basis@c.T
            left=g.copy();right=-g.copy()
            for i in (0,1):
                left[:,i,i]-=v[:,i]/limit
                right[:,i,i]+=v[:,i]*limit
            worst=0.
            for sign,mat in ((1,left),(-1,right)):
                e,V=np.linalg.eigh(mat);err=-e[:,0];worst=max(worst,float(err.max()))
                for j in np.argsort(err)[-fit['metric_cuts_per_side']:]:
                    if err[j]<=1.e-8:continue
                    vec=V[j,:,0];q0,q1=vec**2
                    qg=float(vec@g[j]@vec)
                    mult=1/limit if sign==1 else -limit
                    rows.append(mult*np.r_[q0*basis[j],q1*basis[j]])
                    rhs.append(sign*qg-mult)
            if worst<=1.e-8:return c,it+1
            lp=linprog(np.zeros(2*n),A_ub=np.array(rows),b_ub=rhs,
                 bounds=[(fit['metric_floor']-1,fit['metric_ceiling']-1)]*(2*n),method='highs')
            if not lp.success:break
            c=lp.x.reshape(2,n)
        return None,it+1

    prev,err0=measured(old);best=old;lo=1.;hi=prev;history=[]
    for _ in range(fit['metric_bisections']):
        mid=(lo+hi)/2;c,iterations=attempt(mid,best)
        history.append([mid,c is not None,iterations])
        if c is None:lo=mid
        else:best=c;hi=mid
    # The LP fit is a proposal. Use actual meridian length, smoothness and curvature before replacing the fixed clock.
    from scipy.interpolate import BPoly
    # Each of these is a genuine piecewise polynomial, so the following profile derivatives are analytic.
    _,bp=parent.clock_values(clock.base,clock.S,clock.alpha,clock.L,np.array([0.,.5,1.]))
    P0=BPoly(np.asarray(bp)[:,None],np.array([0.,1.]))
    t=np.linspace(0.,1.,fit['clock_checks']);p0=P0(t)
    rad=np.stack([np.nan_to_num(clock.spline(t,k),nan=0.) for k in range(3)])
    choices=[]
    for h in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,0.):
        c=old+h*(best-old);v=1+rad[0]@c.T;dv=rad[1]@c.T;ddv=rad[2]@c.T
        J=clock.L**2*v[:,0];Jp=clock.L**2*dv[:,0]
        Q=p0**2*v[:,1];Qp=2*p0*P0(t,1)*v[:,1]+p0**2*dv[:,1]
        Qpp=2*(P0(t,1)**2+p0*P0(t,2))*v[:,1]+4*p0*P0(t,1)*dv[:,1]+p0**2*ddv[:,1]
        K=(-2*J*Q*Qpp+J*Qp**2+Jp*Q*Qp)/(4*J**2*Q**2)
        length=float(np.trapezoid(np.sqrt(J),t));raw=measured(c)
        row=dict(step=h,length=length,min_p=float(np.sqrt(Q).min()),k=[float(K.min()),float(K.max())],
             factor=raw[0],gram=raw[1],area=float(2*np.pi*np.trapezoid(np.sqrt(J*Q),t)))
        choices.append(row)
        if length>=fit['required_length'] and max(abs(K))<=fit['clock_curvature_ceiling'] and raw[0]<=prev+1e-8:
            clock.controls=c.copy();break
    return dict(old_factor=prev,old_gram=err0,bisection=history,choices=choices,controls=clock.controls.tolist())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['operator'];fit=cfg['joint_step'];clock=parent.inlet.Clock(opt);start=time.perf_counter_ns()
    b,h_old,q,H=opt['cap'];S=b/h_old;alpha=h_old*q
    marks=[];prepared=[]
    for idx,rec in enumerate(cfg['analytic_definitions']):
        with np.load(src/rec['name']) as z:
            u=z['edge_u'];low=z['lower'];beta=float(z['beta']);tau=beta/max(opt['beta'])
            h=fit['starting_h']+tau*(fit['terminal_h']-fit['starting_h'])
            cap=[S*h,h,alpha/h,H]
            ref=analytic.Shoulder(z['u'],z['s'],z['source'],z['means'])
            rim=ref.traces(opt['end']);cloud=(z['hardX'],z['hardN'])
            prepared.append((tau,beta,h,cap,rim,u,low,cloud))
            marks.append((beta,low,u))
    # Reuse the exact chord calculation with the new *first* cap and all intervening h.
    baseopt={**opt,'cap':[S*fit['starting_h'],fit['starting_h'],alpha/fit['starting_h'],H]}
    L,charge=moving.plan_length(marks,baseopt,fit);baseopt['bridge_length']=L
    fit['required_length']=max(v['arc_charge'] for v in charge)+.012
    joint=JointClock(clock,baseopt,fit)
    book=dict(length=L,turns=charge,hard_sources=cfg['analytic_definitions'],stages=[],phases=[])
    def file(name,**data):
        p=out/name;np.savez_compressed(p,**data);return parent.inlet.file_info(p)
    def save():
        book['inner_ns']=time.perf_counter_ns()-start
        p=out/'temp.json';p.write_text(json.dumps(parent.inlet.plain(book),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,v):print('SHARED_RADIAL_GRAM',k,json.dumps(parent.inlet.plain(v),allow_nan=False),flush=True)
    surfaces=[];global_hard=[]
    for i,(tau,beta,h,cap,rim,u,low,cloud) in enumerate(prepared):
        right=G.cap_six(S,h,H,alpha,u)
        core=parent.ConvexLeg(G.Edge(u,low),G.Edge(u,right),L,fit['new_shape_widths'],opt['phase_widths'],opt['density_widths'])
        leg=NarrowLeg(core,rim,S,h,H,alpha,tau,fit)
        f=Surface(leg,clock,{**baseopt,'cap':cap},tau,fit);f.ref=joint
        hard=moving.hard_sample(f,cloud,f.options,PER*np.arange(197)/197,alpha)
        k=np.arange(0,len(hard[0]),max(1,len(hard[0])//fit['work_hard_points']))
        work=(hard[0][k],hard[1][k]);global_hard.append(cloud)
        with np.load(src/cfg['transferred_definitions'][i]['name']) as pred:c_old=pred['spatial_controls']
        train=moving.grid(*fit['work_grid'],0,fit['extra_stations'])
        shape=moving.grid(*fit['shape_grid'],1,fit['extra_stations'])
        vals=[]
        for weight in (0.,.35,.70,1.):
            c=weight*c_old
            _,_,a=moving.loss(f,*train,c,work,False,shape)
            vals.append(dict(weight=weight,**a))
        chosen=min(vals,key=lambda w:w['energy'])['weight']
        controls=chosen*c_old
        az=PER*(np.arange(463)+.229)/463;ds=np.array([1.,L,1.,L**2,L,1.])[:,None,None]
        boundary=[]
        for x,field in ((0.,analytic.six(rim,az)),(1.,G.cap_six(S,h,H,alpha,az))):
            W,reg=f.material(np.full_like(az,x),az,controls)
            boundary.append(np.linalg.norm(W/ds-field,axis=-1).max(axis=1).tolist())
        row=dict(beta=beta,cap=cap,seeding=vals,selected=chosen,hard_mismatch=boundary,iterations=[],layouts=[])
        surfaces.append([f,controls,work,row]);book['phases'].append(row)
        emit('new_world',dict(beta=beta,seed=chosen,boundary=boundary,measures=vals));save()
    for stage,count in enumerate(fit['stage_iterations']):
        m=metric_step(joint,surfaces,fit)
        book['stages'].append(m);save();emit('metric',dict(stage=stage,**m))
        fit['iterations']=count
        for i,(f,c,hard,row) in enumerate(surfaces):
            def update(hist,coeff,fd):
                row['iterations'][-1]=dict(history=hist,fd=fd)
                save()
            row['iterations'].append({})
            c,hist,fd=moving.optimize(f,c,hard,out/f'active-{stage}-{i}.npz',update)
            surfaces[i][1]=c
            emit('physical',dict(stage=stage,time=f.tau,accepted=sum(z['accepted'] for z in hist),
                attempts=len(hist),fd=fd,first=hist[0]['old'],last=hist[-1]['old']))
    # Freeze both radial factors and the three Cartesian representations before the independent layouts.
    for i,(f,c,_,row) in enumerate(surfaces):
        opt1=f.options;phase=f.tau*PER/4;u=prepared[i][5]
        row['definition']=file(f'complete-analytic-narrow-bridge-{i}.npz',controls=c,metric_controls=joint.controls,
            metric_knots=joint.spline.t,shape_knots=f.knots,frequencies=f.cf,L=L,phase=phase,
            cap=opt1['cap'],lower_archive=cfg['analytic_definitions'][i]['sha256'])
        for j,gr in enumerate(fit['held_layouts']):
            x,u0=moving.grid(*gr,j,fit['held_extra']);u1=u0+phase
            W=[];J=[]
            for k in range(0,len(x),fit['read_chunk']):
                a=slice(k,k+fit['read_chunk']);p,det=f.material(x[a],u1[a],c);W.append(p);J.append(det)
            W=np.concatenate(W,axis=1);J=np.concatenate(J)
            row0,(oldvals,bends,norm)=parent.entire(W,x,u0,clock,opt1,global_hard[i])
            sc=joint.scale(x);T=W[1:3].transpose(1,0,2)/sc[:,:,None]
            mu=np.linalg.eigvalsh(T@T.transpose(0,2,1))
            xx=W[0,:,:2];wp=W[1:3,:,:2]
            da=(xx[:,0]*wp[:,:,1]-xx[:,1]*wp[:,:,0])/np.sum(xx*xx,axis=1)
            jy=W[1,:,2]*da[1]-W[2,:,2]*da[0]
            row0.update(gram_baseline=row0['gram'],eigen_baseline=row0['eigen'],gram=float(abs(mu-1).max()),
                eigen=[float(mu.min()),float(mu.max())],material_jac=float(J.min()),height_az_jac=float(jy.min()),
                bounds=f.bounds(c),reference_length=L)
            row0['file']=file(f'complete-analytic-narrow-{i}-{j}.npz',q=x,u=u0,six=W,N=norm,lambda_P=sc,
                original_g=oldvals,joint_g=mu,curvature=bends,J=J,height_az_jac=jy)
            row['layouts'].append(row0);save();emit('held',dict(time=f.tau,layout=j,**row0))
    emit('complete',dict(inner_ns=book['inner_ns'],length=L,charges=charge,
        definitions=[row['definition'] for row in book['phases']]))


if __name__=='__main__':main()
