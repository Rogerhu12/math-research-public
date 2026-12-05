"""Use both complete stored physical layouts to measure one radial coordinate and change an actual world and foliation."""
import hashlib,json,sys,time
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse import coo_matrix,csr_matrix,eye,hstack,vstack
from scipy.optimize import linprog
import r938_read_the_intrinsic_gradient_and_transport_the_horizontal_length_of_a_trial_polar_foliation_on_a_complete_immersion as intrinsic
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring
import r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface as maps
import r938_reconstruct_a_radial_conformal_metric_from_the_full_polar_capacity_area_profile_and_both_principal_stretches as stored
import r938_correct_a_whole_polar_material_foliation_and_certify_the_gauss_curvature_of_its_reciprocal_radius as fol
import r938_recover_the_multimode_dirichlet_form_and_its_spatial_derivative_on_both_complete_registered_polar_rims as forms

TAU=2*np.pi

def columns(q,u,spec):
    D=np.zeros((6,len(q),3,len(spec)));dQ=np.zeros((6,len(q),len(spec)))
    for j,(center,width,channel,m) in enumerate(spec):
        channel=int(channel);m=int(m)
        t=(q-center)/width;p=np.maximum(0.,1-t*t)
        w=p**4
        wp=-8*t*p**3/width
        wpp=(48*t**2*p**2-8*p**3)/width**2
        phase=np.pi/2 if channel==1 else 0.
        a=m*u-phase
        v=np.cos(a);vu=-m*np.sin(a);vuu=-m*m*v
        jet=np.stack((w*v,wp*v,w*vu,wpp*v,wp*vu,w*vuu))
        if channel==3:dQ[:,:,j]=jet
        else:D[:,:,channel,j]=jet
    return D,dQ

def angle_transport(st,W,Q,rings,angles,substeps):
    _,_,A,x,u=st
    ids,_,layers=forms.quadrature(x,u,rings,angles)
    T=W[1:3,ids].transpose(1,0,2)
    inv=np.linalg.inv(T@T.transpose(0,2,1))
    velocity=np.einsum('nij,jn->ni',inv,Q[1:3,ids])
    positive=float(velocity[:,0].min())
    if positive<=0:return dict(radial_flow_positive=False,minimum=positive)
    slope=velocity[:,1]/velocity[:,0];rows=[];knots=[];endmaps=[]
    def fit(arg,f):
        a=np.mod(arg,TAU);order=np.argsort(a);a=a[order];f=f[order]
        return CubicSpline(np.r_[a,a[0]+TAU],np.r_[f,f[0]],bc_type='periodic',extrapolate='periodic')
    for at,(layer,_) in enumerate(layers):
        j=ids[layer];rows.append(fit(u[j],slope[layer]));knots.append(float(x[j[0]]))
        if at==0 or at==len(layers)-1:endmaps.append(fit(u[j],A[0,j]-u[j]))
    s=np.arange(2*angles)*TAU/(2*angles);y=s.copy();log_jac=np.zeros_like(s)
    for i,(l,r) in enumerate(zip(knots[:-1],knots[1:])):
        h=(r-l)/substeps
        for m in range(substeps):
            def field(phi,t):
                v=(1-t)*rows[i](phi)+t*rows[i+1](phi)
                dv=(1-t)*rows[i](phi,1)+t*rows[i+1](phi,1)
                return v,dv
            k1,j1=field(y,m/substeps);k2,j2=field(y+h*k1/2,(m+.5)/substeps)
            k3,j3=field(y+h*k2/2,(m+.5)/substeps);k4,j4=field(y+h*k3,(m+1)/substeps)
            y+=h*(k1+2*k2+2*k3+k4)/6;log_jac+=h*(j1+2*j2+2*j3+j4)/6
    start=s+endmaps[0](s);finish=y+endmaps[1](y)
    delta=finish-start
    deriv=np.exp(log_jac)*(1+endmaps[1](y,1))/(1+endmaps[0](s,1))
    return dict(radial_flow_positive=True,minimum=positive,actual_endpoint_change=float(abs(delta).max()),
                cyclic_phase=float(np.mean(delta)),minimum_endpoint_derivative=float(deriv.min()),
                maximum_endpoint_derivative=float(deriv.max()),rows=len(rows),angular_marches=len(s))

class Test:
    def __init__(self,st,clock,spec,hard,r):
        self.st=st;self.W,self.Q,self.A,self.x,self.u=st
        self.q=self.Q[0];self.a=self.A[0];self.clock=clock;self.spec=spec;self.hard=hard;self.r=r

    def state(self,c):
        W=self.W.copy();q,a=fol.identity(self.q,self.a)
        if np.any(c):
            for i in range(0,len(self.q),256):
                sl=slice(i,i+256);D,dq=columns(self.q[sl],self.a[sl],self.spec)
                W[:,sl]+=np.einsum('kncj,j->knc',D,c);q[:,sl]+=dq@c
        data=intrinsic.fields(W,q,self.clock);book,peaks=intrinsic.envelope(q[0],data)
        Z,jac=ring.shared.material_jets(W,q,a);g,(_,ev,_)=maps.metric_read(Z,self.clock,q[0])
        k,N=ring.physical.curvature(W)
        rr=max(self.r,float(np.linalg.norm(self.hard[0],axis=1).max())/5,float(np.linalg.norm(W[0],axis=1).max())/5)
        hits=ring.contacts(W,N,self.hard,rr,58)
        book.update(gram=float(g['gram']),curvature=float(abs(k).max()),radius=float(np.linalg.norm(W[0],axis=1).max()),
                    balls=[float(h['depth'].max()) for h in hits],ball_radius=float(rr),minimum_radial_derivative=float(q[1].min()),
                    true_cartesian_move=float(np.linalg.norm(W[0]-self.W[0],axis=1).max()))
        return dict(W=W,q=q,a=a,Z=Z,jac=jac,ev=ev,k=k,N=N,data=data,summary=book)

    def phase(self,ss,index=0):
        W,q=ss['W'],ss['q']
        work=np.stack([maps.compose(W[:,:,i],self.Q,self.A) for i in range(3)],axis=2)
        label=maps.compose(q,self.Q,self.A)
        return [angle_transport(self.st,work,label,65+8*index,119+12*index,t) for t in (1,3)]

    def rows(self,ids,ss):
        W,q=ss['W'][:,ids],ss['q'][:,ids]
        data=intrinsic.fields(W,q,self.clock)
        D,dq=columns(self.q[ids],self.a[ids],self.spec)
        z=q[0];h=np.minimum(5e-6,.4*np.maximum(0,np.minimum(z,1-z)));h=np.maximum(h,1e-13)
        zl=np.maximum(0,z-h);zh=np.minimum(1,z+h)
        _,_,pl,ll=self.clock.first(zl);_,_,pr,lr=self.clock.first(zh)
        dw=((lr-pr)-(ll-pl))/(zh-zl)
        return data,D,dq,intrinsic.variation(data,D,dq,dw)

def main():
    begin=time.perf_counter_ns();cfg,src,out=map(Path,sys.argv[1:4])
    req=json.loads(cfg.read_text())['operator'];world,_,hard,*_=ring.previous.reconstruct(src,req)
    def read(rec):
        p=src/rec['name']
        with p.open('rb') as r:
            if p.stat().st_size!=rec['bytes'] or hashlib.file_digest(r,'sha256').hexdigest()!=rec['sha256']:
                raise ValueError('Archived bytes changed '+p.name)
        return np.load(p,allow_pickle=False)
    def save(name,**arr):
        p=out/name;np.savez_compressed(p,**arr)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    with read(req['continued_conformal_clock']) as z:clock=stored.ConformalClock(world.selected,z['knots'],z['coefficients'])
    cutoff=max(.114,world.xh+.004);spec=[]
    for x in np.linspace(cutoff+.055,.94,8):
        w=min(x-cutoff,.992-x,.175)
        for channel in range(4):
            modes=(1,3,5,7) if channel in (0,1) else (0,2,4,6,8)
            spec.extend((x,w,channel,m) for m in modes)
    spec=np.asarray(spec);sc=np.where(spec[:,2]==3,.0012,.0032)*spec[:,1]/.15
    models=[];n=len(spec);zero=np.zeros(n)
    for rec in req['last_surfaces']:
        with read(rec) as f:
            keys=('material_six','material_x_jet','material_u_jet','working_x','working_u')
            models.append(Test([f[k] for k in keys],clock,spec,hard,req['tube_radius']))
    states=[m.state(zero) for m in models]
    old=[s['summary'] for s in states]
    report=dict(initial=old,initial_phase=[m.phase(s,i) for i,(m,s) in enumerate(zip(models,states))])
    print('TRIAL_POLAR_TRANSPORT initial',json.dumps(report),flush=True)
    den=np.array([max(z['radial_log_max'] for z in old),max(z['integral_of_sampled_level_maxima'] for z in old)])
    den=np.maximum(den,.001)
    rows=[];rhs=[];nbins=32
    for m,s in zip(models,states):
        iq=np.clip((m.q*nbins).astype(int),0,nbins-1)
        sector=np.mod((m.a/TAU*12).astype(int),12);cell=iq*12+sector
        for k,key in enumerate(('radial','transverse')):
            v=s['data'][key];order=np.argsort(-abs(v))
            ids=np.unique(np.r_[order[np.unique(cell[order],return_index=True)[1]],order[:70]])
            for group in np.array_split(ids,max(1,int(np.ceil(len(ids)/64)))):
                data,_,_,J=m.rows(group,s);jac=J[k]*sc/den[k]
                col=np.zeros(len(group),int) if k==0 else 1+iq[group]
                block=coo_matrix((-np.ones(len(group)),(np.arange(len(group)),col)),shape=(len(group),1+nbins)).tocsr()
                for sign in (-1,1):
                    rows.append(hstack((sign*csr_matrix(jac),block,csr_matrix((len(group),n)))))
                    rhs.extend(-sign*v[group]/den[k])
    # A centered finite difference uses a superposition of all world and radial columns.
    m=models[0];idx=np.linspace(0,len(m.q)-1,127,dtype=int);s=states[0]
    data,D,dq,(jr,jb)=m.rows(idx,s);vec=sc*np.sin(.379*np.arange(n)+.77)
    wd=np.einsum('kncj,j->knc',D,vec);qd=dq@vec;eps=7e-6
    vals=[intrinsic.fields(s['W'][:,idx]+sg*eps*wd,s['q'][:,idx]+sg*eps*qd,clock) for sg in (-1,1)]
    err=[float(abs((vals[1][key]-vals[0][key])/(2*eps)-J@vec).max()) for key,J in (('radial',jr),('transverse',jb))]
    report['directional_check']=err
    if err[0]>1e-5 or err[1]>2e-4:raise ArithmeticError(('Intrinsic radial or transport derivative',err))
    ident=eye(n);empty=csr_matrix((n,1+nbins))
    rows.extend((hstack((ident,empty,-ident)),hstack((-ident,empty,-ident))))
    rhs.extend(np.zeros(2*n))
    result=linprog(np.r_[np.zeros(n),1.1,np.full(nbins,1/nbins),np.full(n,.012/n)],
            A_ub=vstack(rows,format='csr'),b_ub=rhs,bounds=[(-1,1)]*n+[(0,None)]*(1+nbins)+[(0,1)]*n,method='highs')
    if not result.success:raise ArithmeticError(result.message)
    step=sc*result.x[:n];report['trials']=[];beststates=states;accepted=0.;best=2.1
    for amp in (1.,.5,.2,.08,.032,.012):
        c=amp*step
        global_lower=1-np.sum(abs(c[spec[:,2]==3])*8/spec[spec[:,2]==3,1])
        if global_lower<=.07:report['trials'].append(dict(amplitude=amp,minimum_derivative_bound=float(global_lower)));continue
        trial=[m.state(c) for m in models];z=[s['summary'] for s in trial]
        price=1.1*max(y['radial_log_max'] for y in z)/den[0]+max(y['integral_of_sampled_level_maxima'] for y in z)/den[1]
        feasible=all(v['gram']<=o['gram']+.004 and v['curvature']<=o['curvature']+.035 and
                     max(np.subtract(v['balls'],o['balls']))<=.00035 and v['radius']<=o['radius']+.002 for o,v in zip(old,z))
        report['trials'].append(dict(amplitude=amp,read=z,geometry_eligible=bool(feasible),objective=float(price),
                                     minimum_derivative_bound=float(global_lower)))
        if feasible and price<best-1e-6:best=float(price);accepted=amp;beststates=trial
    report.update(accepted=accepted,price=float(best),final_phase=[m.phase(s,i) for i,(m,s) in enumerate(zip(models,beststates))],
                  final=[s['summary'] for s in beststates],direction=save('transport-world-and-material-direction.npz',
                  center_width_channel_mode=spec,candidate_direction=step,accepted=accepted*step,
                  parent_layouts=[a['sha256'] for a in req['last_surfaces']],radial_metric=req['continued_conformal_clock']['sha256']))
    report['fields']=[]
    for i,(m,s) in enumerate(zip(models,beststates)):
        W=s['W'];q=s['q']
        work=np.stack([maps.compose(W[:,:,j],m.Q,m.A) for j in range(3)],axis=2)
        newQ=maps.compose(q,m.Q,m.A)
        report['fields'].append(save('complete-transport-polar-field-'+str(i)+'.npz',working_six=work,material_six=s['Z'],
               material_x_jet=newQ,material_u_jet=m.A,working_x=m.x,working_u=m.u,metric_eigenvalues=s['ev'],
               principal_curvatures=s['k'],actual_normal=s['N'],gradient_squared=s['data']['b'],laplacian=s['data']['lap'],
               radial_log=s['data']['radial'],transverse=s['data']['transverse'],definition=report['direction']['sha256']))
    report['inner_ns']=time.perf_counter_ns()-begin
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False)+'\n')
    print('TRIAL_POLAR_TRANSPORT complete',json.dumps(report,allow_nan=False),flush=True)

if __name__=='__main__':main()
