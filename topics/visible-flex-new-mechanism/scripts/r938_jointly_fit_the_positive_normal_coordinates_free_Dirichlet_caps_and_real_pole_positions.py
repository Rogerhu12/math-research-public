"""Fit a free positive cap and physical pole to one strictly registered Gauss bridge."""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre

import r938_fit_the_full_torsion_and_register_a_single_closed_position_to_each_true_spindle_disk as old
import r938_preserve_strict_gauss_longitude_and_height_through_every_slope_of_one_meridian as pos
import r938_solve_a_free_complete_spindle_Dirichlet_disk_and_develop_one_regular_position as polar

design=old.design
TERMS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def gp(breaks,order):
    y,w=roots_legendre(order)
    h=.5*np.diff(breaks)
    return ((breaks[:-1,None]+h[:,None]*(1+y)).ravel(),(h[:,None]*w).ravel())


def ang_grid(wa,count):
    u=np.unique(np.r_[np.linspace(0,np.pi/2,count),np.asarray(wa.cuts)/old.design_radius(wa)])
    dense=(u[:,None]+np.array([-.002,-.0004,0,.0004,.002])).ravel()
    u=np.unique(np.clip(dense,0.,np.pi/2))
    a=np.sort(np.clip(np.r_[np.linspace(0,np.pi/2,count),wa.material(u)[0]],0.,np.pi/2))
    a=a[np.r_[True,np.diff(a)>1e-12]];a[0]=0.;a[-1]=np.pi/2
    return a


def compact(cap,operator,coeff):
    c=cap.op
    # Strong determinant and Hessian on a shifted holdout, using the identical polynomial.
    x=(np.arange(25)+.421)/25;u=(np.arange(81)+.271)*2*np.pi/81
    rr,a=np.meshgrid(x*c.rim,u,indexing='ij')
    _,e,lam=polar.evaluate_form(polar.terms(rr*np.cos(a),rr*np.sin(a),c.h,c.cols,c.rim),coeff)
    P=cap.read(cap.r*(np.arange(23)+.271)/23,(np.arange(71)+.41)*2*np.pi/71)
    u=np.arange(128)*2*np.pi/128;cs,sn=np.cos(u),np.sin(u)
    d=np.zeros_like(cs)
    # The normal derivative of the correction potential at the true gnomonic rim.
    for val,q in zip(coeff,operator.cols,strict=True):
        for (i,j),w in q.items():d+=val*w*(i+j)*cs**i*sn**j/operator.rim
    return dict(held_Monge_Ampere=float(abs(e).max()),held_positive_Hessian=float(lam.min()),
                actual_disk=P,normal_derivative_of_potential_correction_range=[float(d.min()),float(d.max())],
                constant_pole_position=[0.,0.,0.])


class Phase:
    def __init__(self,C,wa,spindle,opt):
        self.C,self.wa,self.opt=C,wa,opt.copy()
        self.disk=polar.DirichletDisk(spindle,opt['boundary_modes'],opt['interior_degree'],opt['disk_work'])
        self.cached={}
        b=np.zeros(len(opt['boundary_modes']))
        cap,bd,de,_,_,_=self.make(b)
        self.opt['fixed_widths']=[de.parts[2][1]-de.parts[2][0],de.parts[5][1]-de.parts[5][0]]
        self.breaks=pos.radial_landmarks(C,de,opt['local'])
        self.cached={}
        self.zsize=(opt['local']+3)*opt['modes']
        self.bsize=len(b)
        self.work_x,self.work_w=gp(self.breaks,opt['work_order'])
        self.a=ang_grid(wa,opt['work_angles'])
        # Include narrow normal-density transition cells in the physical integration and holdout.
        self.held_x,self.held_w=gp(self.breaks,opt['held_order'])
        self.held_a=ang_grid(wa,opt['held_angles'])

    def make(self,b):
        key=tuple(map(float,b))
        if key not in self.cached:
            cf,receipt=self.disk.solve(b)
            cap=polar.PhysicalDisk(self.disk,cf,self.opt['disk_rings'],self.opt['disk_angles'])
            bd=pos.Boundary(self.wa,cap,self.opt['inverse_angles'],self.opt['trace_modes'])
            de,lower,info=pos.prepare(self.C,bd,self.opt)
            self.cached[key]=(cap,bd,de,lower,info,receipt)
        return self.cached[key]

    def field(self,b,x,a,w):
        cap,bd,de,m,info,rec=self.make(b)
        return pos.RegisteredField(self.C,a,x,w,bd,cap,de,m,None,self.opt,
                                   self.C.clock.stem,self.wa.area)

    def fitres(self,b,z):
        return self.field(b,self.work_x,self.a,self.work_w).residual(z)

    def summary(self,b,z,held):
        cap,bd,de,m,info,rec=self.make(b)
        x,a,w=(self.held_x,self.held_a,self.held_w) if held else (self.work_x,self.a,self.work_w)
        F=self.field(b,x,a,w)
        if held:F.fixed_height=self.field(b,self.work_x,self.a,self.work_w).state(z)['H']
        return dict(Gauss_chart=info,projected_boundary_height_mean_defect=bd.mean_defect,
                    projected_azimuth_inverse_error=bd.inverse_error,free_positive_disk=rec,
                    disk_and_Dirichlet_Neumann=compact(cap,self.disk,cap.coef),bridge=F.report(z))

    def seed_parent(self,prior):
        with np.load(prior,allow_pickle=False) as d:
            xx=d['x'];aa=d['alpha']
            ix=np.unique(np.linspace(0,len(xx)-1,17).astype(int))
            ia=np.unique(np.linspace(0,len(aa)-1,21).astype(int))
            x=xx[ix];a=aa[ia]
            known=d['A'][np.ix_(ix,ia)];P=d['P'][np.ix_(ix,ia)]
        F=self.field(np.zeros(self.bsize),x,a,old.angle_weight(x))
        B=np.einsum('ij,km->imjk',F.R,F.freq[0]).reshape(len(x)*len(a),-1)
        I=np.einsum('ij,km->imjk',F.I,F.freq[0]).reshape(len(x)*len(a),-1)
        X=np.r_[B,I];Y=np.r_[(known-F.base[0]).ravel(),(P-F.base[3]).ravel()]
        Z=np.linalg.solve(X.T@X+.005*np.eye(X.shape[1]),X.T@Y)
        return Z

    def fit(self,b,z,root,stage,rep,save):
        # All disk derivatives are genuine perturbed positive Dirichlet solves.
        # Normal-column variations reuse the exact same cap and analytically safe chart.
        limit=np.asarray(self.opt['boundary_coefficient_limits'])
        for k in range(self.opt['iterations']):
            F=self.field(b,self.work_x,self.a,self.work_w)
            res=F.residual(z);cost=float(np.linalg.norm(res))
            dz=2.e-5;db=self.opt['boundary_linearization_step']
            rows=[]
            for it in range(self.zsize):
                e=np.zeros_like(z);e[it]=dz
                rows.append((F.residual(z+e)-F.residual(z-e))/(2*dz))
            for it in range(self.bsize):
                e=np.zeros_like(b);e[it]=db
                rows.append((self.fitres(b+e,z)-self.fitres(b-e,z))/(2*db))
            J=np.array(rows).T
            scale=np.maximum(np.linalg.norm(J,axis=0),.04)
            J=J/scale[None,:]
            ncol=J.shape[1];M=J.T@J+self.opt['damping']*np.eye(ncol)
            delta=np.linalg.solve(M,-J.T@res)/scale
            zstep=self.opt['max_normal_step']
            zz=delta[:self.zsize];bb=delta[self.zsize:]
            factor=min(1.,zstep/max(zstep,np.max(abs(zz))),.65/max(.65,np.max(abs(bb)/limit)))
            trial=[]
            for h in (1.,.45,.16,.05):
                b1=np.clip(b+h*factor*bb,-limit,limit);z1=z+h*factor*zz
                try:
                    err=float(np.linalg.norm(self.fitres(b1,z1)))
                    trial.append(dict(fraction=h,b=b1.tolist(),norm=err))
                except (ValueError,FloatingPointError) as ex:
                    trial.append(dict(fraction=h,b=b1.tolist(),failed=str(ex)));continue
                if err<cost*(1-1e-9):
                    b,z=b1,z1;break
            else:h=0.
            rep['iterations'].append(dict(step=k,work_norm_before=cost,scaled_J_singular_values=
                 np.linalg.svd(J,compute_uv=False).tolist(),global_scale=factor,line_search=trial,
                 accepted_fraction=h,physical_boundary=b.tolist()))
            fname=root/(stage+'-latest.npz')
            np.savez_compressed(fname,boundary=b,normal=z,fixed_widths=self.opt['fixed_widths'])
            rep['latest']=design.identity(fname);save()
            if h==0:break
        return b,z


def boundary_audit(A,b,z):
    cap,bd,de,m,info,receipt=A.make(b)
    # Full material-rim auxiliary shape pair. Opposite radial orientation
    # at the cap accounts for the minus sign in the mixed curvature.
    a=np.linspace(0.,np.pi/2,401)
    F=A.field(b,np.array([1.]),a,np.ones(1));s=F.state(z)
    u=F.uB;j=s['j'][0];Y=s['Y'][0];r=np.sqrt(1-Y*Y)
    phi=F.v[0]*s['A'][0]-s['P'][0];co=np.cos(phi);sn=np.sin(phi)
    L=r*co+s['ya'][0]*sn/r;M=-r*sn+s['ya'][0]*co/r
    ell=L/(F.p[0]*j);mix=M/(F.p[0]*j)
    radial=F.vp[0]*j*co/r-s['As'][0]*M/j
    kr,kru,ka,_,_=A.disk.shape(cap.r,u,cap.coef);p=cap.P
    er=np.column_stack((np.cos(u),np.sin(u),0*u))
    et=np.column_stack((-np.sin(u),np.cos(u),0*u))
    ez=np.array([0.,0.,1.]);cr=np.cos(cap.r);sr=np.sin(cap.r)
    f=-cr*er+sr*ez;xi=sr*er+cr*ez
    integrand=p*((ka-ell)[:,None]*et+(-kru-mix)[:,None]*f)
    Z=design.primitive(integrand,u)
    # Fix the allowed axis translation gauge: on a four-mirror extension a
    # centered Cartesian Z has horizontal component zero on the opposite axis.
    Z[:,0]-=Z[-1,0]; Z[:,1]-=Z[0,1]
    value=polar.dot(Z,xi)/cr
    Z[:,2]-=np.trapezoid(value,u)/(u[-1]-u[0])
    value=polar.dot(Z,xi)/cr
    normal=polar.dot(Z,er)
    sha=np.column_stack((ell,mix,radial,ka,-kru,kr))
    _,Dr,Du,Drr,Dru,Duu=cap.six(np.array([cap.r]),u)[:,0]
    N=np.cross(Dr,Du);N/=np.linalg.norm(N,axis=-1)[:,None]
    physical=np.column_stack((-polar.dot(N,Duu)/p**2,polar.dot(N,Dru)/(cap.S*p),
                              -polar.dot(N,Drr)/cap.S**2))
    return dict(rim_grid=u,matched_material_shape_columns=sha,
                gauge_aligned_Dirichlet_difference=value,radial_Neumann_difference=normal,
                full_density_j=j,full_normal_Y=Y,Cartesian_cap_second_form_in_target_frame=physical),dict(
       annulus_minus_auxiliary_spatial_shape=np.max(abs(sha[:,:3]-sha[:,3:]),axis=0).tolist(),
       Cartesian_cap_minus_auxiliary_shape=np.max(abs(physical-sha[:,3:]),axis=0).tolist(),
       annulus_minus_Cartesian_cap_shape=np.max(abs(physical-sha[:,:3]),axis=0).tolist(),
       auxiliary_Dirichlet_difference=float(abs(value).max()),auxiliary_Neumann_difference=float(abs(normal).max()),
       normal_shear_difference=float(abs((-kru-mix)).max()),
       scope='Same original longitude; auxiliary potential tensor, and independently the Cartesian disk second form in the prescribed metric frame. A nonzero Dirichlet mismatch is recorded before using any equal-boundary DtN identity.')


def equal_angle(points,U,uq):
    U=U.copy();U[0]=0.;U[-1]=np.pi/2
    if np.min(np.diff(U))<=0:raise ValueError('True material longitude nodes collided')
    P=CubicSpline(U,points,axis=0)(uq)
    P[0,1]=0;P[-1,0]=0
    left=P[:-1];rev=P[-1:0:-1]
    return np.concatenate((left,rev*[-1,1,1],left*[-1,-1,1],rev*[1,-1,1]))


class Closed(old.Closed):
    def values(self,x,u):
        tar={k:(old.endpoint_tables(self.wa,self.cap,'left',u,self.H,self.stem)
                if k=='left' else self.cap.jets(u,self.H)) for k in ('left','right')}
        result=[]
        for i,j in TERMS:
            Y=old.trig_at(self.raw(x,nu=i),u,j)/self.L**i
            for tag,end in [('left',0.),('right',1.)]:
                for h in range(3):
                    gap=tar[tag][h,j]-old.trig_at(self.raw(end,nu=h),u,j)/self.L**h
                    Y+=old.hermite_weight(x,tag,h,i,self.L,self.width)[:,None,None]*gap
            result.append(Y)
        return np.array(result)


def read_geometry(W,p):
    X,T,U,TT,TU,UU=W
    p=np.asarray(p)[:,None]
    U=U/p[...,None];TU=TU/p[...,None];UU=UU/p[...,None]**2
    E=polar.dot(T,T);F=polar.dot(T,U);G=polar.dot(U,U)
    cross=np.cross(U,T);area=np.linalg.norm(cross,axis=-1)
    N=cross/np.maximum(area,1e-100)[...,None]
    h1=-polar.dot(TT,N);h2=-polar.dot(TU,N);h3=-polar.dot(UU,N)
    det=np.maximum(area**2,1e-100)
    H=.5*(h1*G-2*h2*F+h3*E)/det;K=(h1*h3-h2**2)/det
    return .5*(abs(E+G-2)+np.hypot(E-G,2*F)),area,abs(H)+np.sqrt(np.maximum(0,H**2-K)),N


def closed(A,b,z,root,stage,report,save):
    from scipy.interpolate import make_interp_spline
    C=A.C;opt=A.opt;cap,bd,de,lower,info,receipt=A.make(b)
    # A single stationary numerical representation. Every narrow density layer
    # also appears in station selection, and every integration panel is read afresh.
    x=np.unique(np.r_[np.linspace(0,1,opt['close_radial']),A.breaks])
    x=x[np.r_[True,np.diff(x)>2e-8]];x[0]=0.;x[-1]=1.
    nr,nu=len(x),opt['close_angles']
    a=ang_grid(A.wa,opt['close_original_angles'])
    uq=np.linspace(0,np.pi/2,nu//4+1)
    xq,w=gp(x,opt['position_order']);F=A.field(b,xq,a,w)
    F.fixed_height=A.field(b,A.work_x,A.a,A.work_w).state(z)['H'];field=F.state(z)
    increments=C.L*np.einsum('ij,ijak->iak',w.reshape(nr-1,-1),
                        field['V'].reshape(nr-1,-1,len(a),3),optimize=True)
    X=F.x0[None]+np.concatenate((np.zeros((1,len(a),3)),np.cumsum(increments,axis=0)))
    H=field['H']
    Fs=A.field(b,x,a,old.angle_weight(x));ends=Fs.state(z)
    coords=a[None,:]+ends['A']
    coeff=np.fft.rfft(np.stack([equal_angle(row,ax,uq) for row,ax in zip(X,coords,strict=True)]),axis=1)/nu
    raw=make_interp_spline(x,coeff,k=5,axis=0)
    closed_map=Closed(raw,A.wa,cap,H,F.stem,C.L,.25)
    fname=root/(stage+'-one-closed-position.npz')
    np.savez_compressed(fname,angular_count=nu,knots=raw.t,coefficients=raw.c,degree=raw.k,
        meridian_length=C.L,fixed_correction_fraction=.25,stem=F.stem,pole=H,phase=A.wa.phase,
        h=cap.op.h,polynomial_boundary=b,normal_controls=z,radial_density_edges=A.breaks,
        fixed_widths=opt['fixed_widths'],**cap.snapshot())
    report['single_position_file']=design.identity(fname);save()
    u=(np.arange(nu)+.347)*2*np.pi/nu
    seams=closed_map.values(np.array([0.,1.]),u)
    ta=[old.endpoint_tables(A.wa,cap,'left',u,H,F.stem),cap.jets(u,H)]
    seam_errors=[[float(np.max(abs(seams[k,i]-ta[i][h,j]))) for k,(h,j) in enumerate(TERMS)] for i in range(2)]
    maxg=0.;kap=0.;mina=np.inf;sup=np.inf;worst=None;peak=None
    cloud=[];normals=[]
    holds=np.unique(np.r_[0,1,(x[:-1]+x[1:])/2,x[:-1]+.157*np.diff(x),
                          x[:-1]+.842*np.diff(x)])
    for block in np.array_split(holds,max(1,len(holds)//8)):
        W=closed_map.values(block,u);G,area,curv,N=read_geometry(W,C.value(block)[3])
        ii,jj=np.unravel_index(G.argmax(),G.shape)
        if G[ii,jj]>=maxg:maxg=float(G[ii,jj]);worst=[float(block[ii]),float(u[jj])]
        ii,jj=np.unravel_index(curv.argmax(),curv.shape)
        if curv[ii,jj]>=kap:kap=float(curv[ii,jj]);peak=[float(block[ii]),float(u[jj])]
        mina=min(mina,float(area.min()));sup=min(sup,float(polar.dot(W[0],N).min()))
        if len(block):cloud.append(W[0][len(block)//2,::max(1,nu//20)]);normals.append(N[len(block)//2,::max(1,nu//20)])
    # Include all three pieces and both reflections in the actual chord reads.
    ru=np.arange(28)*2*np.pi/28
    ca=cap.six(cap.r*np.linspace(.002,1,13),ru);xx=ca[0].copy();xx[...,2]+=H
    nn=np.cross(ca[1],ca[2]);nn/=np.linalg.norm(nn,axis=-1)[...,None]
    cloud.extend([xx.reshape(-1,3),np.array([[0.,0.,H]])])
    normals.extend([nn.reshape(-1,3),np.array([[0.,0.,1.]])])
    al,xy,k=A.wa.material(ru)
    for h in (0.,F.stem):
        cloud.append(np.column_stack((xy,0*ru+h)));normals.append(np.column_stack((np.cos(al),np.sin(al),0*ru)))
    X=np.concatenate(cloud);N=np.concatenate(normals)
    X=np.concatenate((X,X*[1,1,-1]));N=np.concatenate((N,N*[1,1,-1]))
    largest=0.;slack=1.;idx=None
    for i in range(0,len(X),32):
        delta=X[None,:,:]-X[i:i+32,None,:];sq=polar.dot(delta,delta)
        largest=max(largest,float(sq.max()))
        ratios=np.where(sq>1e-20,1-.5*abs(polar.dot(delta,N[i:i+32,None,:]))/np.maximum(1e-100,sq),np.inf)
        a0,b0=np.unravel_index(ratios.argmin(),ratios.shape)
        if ratios[a0,b0]<slack:slack=float(ratios[a0,b0]);idx=[int(i+a0),int(b0)]
    rd=cap.read(cap.r*(np.arange(33)+.37)/33,(np.arange(89)+.27)*2*np.pi/89)
    origin=np.linalg.norm(X,axis=-1)
    return dict(closed_map_seam_sixjet_errors=seam_errors,raw_position_seam_max=float(np.linalg.norm(field['gap'],axis=-1).max()),
        physical_pole=H,disk=rd,whole_relative_Gram=max(maxg,rd['relative_Gram']),
        normalized_area_min=min(mina,rd['normalized_area_min'],1.),Gram_label_on_bridge=worst,
        peak_curvature=max(kap,rd['principal_curvature_peak'],float(max(k))),bridge_curvature_label=peak,
        support_min_sample=min(sup,float(polar.dot(X,N).min())),diameter_lower=largest**.5,
        origin_sample=float(origin.max()),ordered_r025_ball_slack=slack,ball_pair=idx,
        smallest_density_panel=float(np.diff(A.breaks).min()),source_position_order=opt['position_order'],
        physical_bridge_rings=len(holds),scope='One same-time C2-closed position with inherited waist, one new complete cap, and one fixed-width correction. Finite reads only.')


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent-config','parent-dir','out'):ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());pc=json.loads(o.parent_config.read_bytes())
    opt=cfg['design'];root=o.out;root.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    doc=dict(status='entered',old_six_axis_optimizations=0,old_torsion_fits=0,phases=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=root/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(root/'summary.json')
    save()
    try:
        for name,pin in cfg['parents'].items():
            if design.identity(o.parent_dir/name)['sha256']!=pin:raise ValueError('Parent member mismatch '+name)
        with np.load(o.parent_dir/'level-1-independent.npz',allow_pickle=False) as d:
            zshared=d['controls'];prior_H=d['hpair'];meridian_root=float(d['zeta']);axis_roots=d['tilt'].copy()
        waist=design.load_module(o.parent_config.parent.parent/pc['inlet_source'])
        inlet=design.Inlet(waist,pc['physical_phases'],pc['angular_arc_widths'])
        clk=design.Clock(inlet,pc['design'],pc['levels'][-1]['held_sites'])
        clk.last_real=zshared.copy();clk.root_height=meridian_root;clk.root_rates=axis_roots
        C=old.Cardinal(clk,zshared,pc['all_angles']['radial'],pc['all_angles']['quadrature'])
        for i,ph in enumerate(inlet.phases):
            stage='phase-'+str(i);wa=inlet.waists[i]
            A=Phase(C,wa,clk.caps[i],opt);b0=np.zeros(A.bsize);zz=np.zeros(A.zsize)
            prior=o.parent_dir/('all-angle/phase-'+str(i)+'-held-normal-field.npz')
            zseed=A.seed_parent(prior)
            choices=[zz,zseed,.15*zseed]
            norms=[float(np.linalg.norm(A.fitres(b0,q))) for q in choices]
            z0=choices[int(np.argmin(norms))]
            tag=root/(stage+'-admitted-initial.npz')
            np.savez_compressed(tag,normal=z0,disk_boundary=b0,prior_height=prior_H[i],source_index=i,
                                fixed_widths=A.opt['fixed_widths'],breaks=A.breaks,shared_controls=zshared)
            rep=dict(phase=ph,old_actual_height=float(prior_H[i]),seed_objectives=norms,
                    admitted_initial=design.identity(tag),iterations=[],initial=A.summary(b0,z0,False),
                    resolved_panels=len(A.breaks)-1,smallest_panel=float(np.diff(A.breaks).min()))
            doc['phases'].append(rep);save()
            b,z=A.fit(b0,z0,root,stage,rep,save)
            rep['held']=A.summary(b,z,True);save()
            raw_rim,rep['full_rim_Dirichlet_to_Neumann_audit']=boundary_audit(A,b,z)
            rname=root/(stage+'-complete-rim-identity.npz');np.savez_compressed(rname,**raw_rim)
            rep['full_rim']=design.identity(rname);save()
            F=A.field(b,A.held_x,A.held_a,A.held_w)
            F.fixed_height=rep['held']['bridge']['fitted_pole'];state=F.state(z)
            fn=root/(stage+'-physical-normal-field.npz')
            np.savez_compressed(fn,x=F.x,alpha=F.a,p=F.p,v=F.v,vp=F.vp,Gnormal=state['N'],torsion=state['T'],
                    A=state['A'],j=state['j'],Y=state['Y'],P=state['P'],world_rim_defect=state['gap'],
                    height=state['H'],shared_controls=zshared)
            rep['field']=design.identity(fn);save()
            rep['closed']=closed(A,b,z,root,stage,rep,save);save()
            print('POSITIVE_FREE_RECEIVER_PHASE',json.dumps(rep,allow_nan=False),flush=True)
        doc['status']='complete';save()
    except Exception as e:
        doc.update(status='partial',exception=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
