"""Read an actual proved entropy graft and measure the two shoulder curvatures and normal-ray contacts."""
import os
for var in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[var]=os.environ.get('TORUS_BLAS_THREADS','1')
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import logsumexp
from torsion_helix_true_local_skin_graph import upper_sqrt,lower_sqrt

def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def dt(x,y):return np.einsum('ni,ni->n',x,y)
def norm(x):return np.linalg.norm(x,axis=-1)

class Soft:
    def __init__(self,c,q,tau):
        self.c=c;self.q=q;self.d=np.sum(c*c,axis=1)/2-q;self.t=tau
        self.maxres=0.;self.maxgap=0.;self.allsite_retries=0
    def batch(self,x,seed):
        n=len(x);D=seed@self.c.T-self.d
        cand=np.argpartition(D,-48,axis=1)[:,-48:]
        def solve(ids,start,scales):
            c=self.c[ids];base=c[:,0];v=c-base[:,None];d=self.d[ids]-self.d[ids[:,:1]];a=start.copy()
            for t in scales:
                for it in range(45):
                    e=np.einsum('nki,ni->nk',v,a)-d
                    lp=e/t-logsumexp(e/t,axis=1)[:,None];p=np.exp(lp)
                    y=np.einsum('nk,nki->ni',p,c);res=a+y-2*x
                    if norm(res).max()<max(2.e-9,t*3.e-5):break
                    vv=c-y[:,None];C=np.einsum('nk,nki,nkj->nij',p,vv,vv)
                    step=-np.linalg.solve(np.eye(3)[None]+C/t,res[:,:,None])[:,:,0]
                    g=dt(step,res);ss=dt(step,step);q=np.einsum('nki,ni->nk',vv,step)/t
                    scale=np.ones(n);stay=norm(res)<=max(1.e-9,t*1.e-5);scale[stay]=0.
                    for j in range(37):
                        diff=scale*g+.5*scale**2*ss+t*logsumexp(lp+scale[:,None]*q,axis=1)
                        bad=(diff>1.e-4*scale*g+2.e-17)&~stay
                        if not np.any(bad):break
                        scale[bad]*=.5
                    a+=scale[:,None]*step
            return a
        def measures(a):
            v=(a@self.c.T-self.d)/self.t;lp=v-logsumexp(v,axis=1)[:,None];p=np.exp(lp);p/=p.sum(axis=1)[:,None]
            y=p@self.c;res=norm(a+y-2*x);cv=self.c[None]-y[:,None]
            cov=np.einsum('nk,nki,nkj->nij',p,cv,cv)
            # Use the primal value directly and the closed dual value independently.
            value=dt(x-y,x-y)+np.trace(cov,axis1=1,axis2=2)/2-p@self.q+self.t*np.sum(p*lp,axis=1)
            dual=-.5*dt(a,a)+2*dt(x,a)-dt(x,x)-self.t*logsumexp(v,axis=1)
            h=4*np.linalg.inv(np.eye(3)[None]+cov/self.t)-2*np.eye(3)[None]
            return value,2*(a-x),h,res,np.abs(value-dual)
        a=solve(cand,seed,[self.t]);meas=measures(a)
        if max(meas[3])>2.e-7:
            scales=sorted(set([z for z in (1.e-3,1.e-4,1.e-5,1.e-6,1.e-7) if z>self.t]+[self.t]),reverse=True)
            a=solve(cand,seed,scales);meas=measures(a)
        if max(meas[3])>2.e-7:
            self.allsite_retries+=1
            ids=np.broadcast_to(np.arange(len(self.c)),(n,len(self.c)));a=solve(ids,a,[self.t]);meas=measures(a)
        self.maxres=max(self.maxres,float(max(meas[3])));self.maxgap=max(self.maxgap,float(max(meas[4])))
        if max(meas[3])>3.e-6:raise ArithmeticError('A soft local query failed the full-site gradient residual')
        return *meas[:3],a
    def __call__(self,x,a):
        out=[self.batch(x[i:i+24],a[i:i+24]) for i in range(0,len(x),24)]
        return [np.concatenate(q,axis=0) for q in zip(*out)]

class Frames:
    def __init__(self,archive):
        with np.load(archive,allow_pickle=False) as q:
            self.L=4*float(q['quarter_length']);n=int(q['ns']);nu=int(q['nu']);D=int(q['grid_denominator']);self.r=float(q['support_radius'])
            w=float(Q(*map(int,q['halfwidth_fraction'])))
            v=q['normals_grid'].reshape(n,nu,3)[:,[0,-1]]/D
            P=q['centers_grid'].reshape(n,nu,3)[:,[0,-1]]/D+self.r*v
        fields=np.stack((P.mean(axis=1),(P[:,1]-P[:,0])/(2*w),v.mean(axis=1)*np.sqrt(1+w*w)),axis=1)
        self.spl=CubicSpline(np.arange(n+1)*self.L/n,np.concatenate((fields,fields[:1])),axis=0,bc_type='periodic')
    def data(self,s,u):
        k=self.spl(s);a=self.spl(s,1);b=self.spl(s,2);zero=np.zeros_like(k[:,0]);q=u[:,None]
        return (k[:,0]+q*k[:,1],a[:,0]+q*a[:,1],k[:,1],b[:,0]+q*b[:,1],a[:,1],zero,
                k[:,2],a[:,2],b[:,2])

class Graft:
    def __init__(self,frames,soft,inner,w,bias):
        self.f=frames;self.S=soft;self.i=inner;self.w=w;self.bias=bias
    def cutoff(self,u):
        t=np.clip((abs(u)-self.i)/(self.w-self.i),0,1);v=1-t;b=self.bias
        c=v**3*(1+3*t+6*t*t)+b*t**3*v**3
        d=-30*t*t*v*v+b*3*t*t*v*v*(1-2*t)
        h=-60*t*v*(1-2*t)+b*(6*t*v*(1-2*t)**2-6*t*t*v*v)
        du=np.sign(u)/(self.w-self.i);return c,d*du,h*du**2
    def shape(self,s,u):
        P,Ps,Pu,Pss,Psu,Puu,N,Ns,Nss=self.f.data(s,u)
        normal=np.cross(Pu,Ps);normal/=norm(normal)[:,None]
        pred=P+self.f.r*normal
        h0,g0,K0,aa=self.S(P,pred);c,du,dd=self.cutoff(u)
        z=np.zeros(len(s));x=P
        for it in range(9):
            if it==0:h,g,K=h0,g0,K0
            else:h,g,K,aa=self.S(x,aa)
            f=h-c*h0
            if abs(f).max()<2.e-12:break
            den=dt(g,N)
            if np.min(den)<.1:raise ArithmeticError('A genuine local column lost vertical increase in the numerical frame')
            z-=f/den;x=P+z[:,None]*N
        if abs(f).max()>1.e-9:raise ArithmeticError('No accurate whole local zero')
        den=dt(g,N);XS0=Ps+z[:,None]*Ns;zs=(c*dt(g0,Ps)-dt(g,XS0))/den
        zu=(du*h0+c*dt(g0,Pu)-dt(g,Pu))/den
        Xs=XS0+zs[:,None]*N;Xu=Pu+zu[:,None]*N
        oriented=np.cross(Xu,Xs);area=norm(oriented);oriented/=area[:,None]
        def q(A,x,y):return np.einsum('ni,nij,nj->n',x,A,y)
        def second(i,j,pi,pj,xij,ppij,co):
            rhs=c*(q(K0,pi,pj)+dt(g0,ppij))+co-q(K,i,j)-dt(g,xij)
            return xij+(rhs/den)[:,None]*N
        yss=second(Xs,Xs,Ps,Ps,Pss+z[:,None]*Nss+2*zs[:,None]*Ns,Pss,0.)
        ysu=second(Xs,Xu,Ps,Pu,Psu+zu[:,None]*Ns,Psu,du*dt(g0,Ps))
        yuu=second(Xu,Xu,Pu,Pu,Puu,Puu,dd*h0+2*du*dt(g0,Pu))
        det=area*area;E,F,G=dt(Xs,Xs),dt(Xs,Xu),dt(Xu,Xu);l,m,n=dt(oriented,yss),dt(oriented,ysu),dt(oriented,yuu)
        H=(G*l+E*n-2*F*m)/(2*det);gauss=(l*n-m*m)/det;disc=np.sqrt(np.maximum(0,H*H-gauss))
        return dict(x=x,normal=oriented,z=z,Xs=Xs,Xu=Xu,Xss=yss,Xsu=ysu,Xuu=yuu,
            E=E,F=F,G=G,IIss=l,IIsu=m,IIuu=n,kmax=abs(H)+disc,area=area,fullzero=np.abs(f),s=s,u=u,
            cutoff_value=c,cutoff_du=du,cutoff_duu=dd,normal_IIuu_per_cutoff_second=dt(oriented,N)*h0/den,
            entropy_at_true_point=h0,entropy_vertical_at_root=den,entropy_on_grafted_zero=h,
            entropy_gradient_dot_graft_normal=dt(g,oriented))

def acceleration_intervals(Y,kcap):
    E,F,G=Y['E'],Y['F'],Y['G'];l,m,n=Y['IIss'],Y['IIsu'],Y['IIuu']
    scale=Y['normal_IIuu_per_cutoff_second'];c2=Y['cutoff_duu'];rows=[]
    for value in np.unique(Y['u']):
        ids=np.flatnonzero(Y['u']==value);lo=-np.inf;hi=np.inf;fixed=0;locked=0
        for j in ids:
            # The longitudinal and mixed entries stay fixed when only chi'' changes.
            dminus=kcap*E[j]-l[j];dplus=kcap*E[j]+l[j]
            if min(dminus,dplus)<=1.e-11:
                fixed+=1;continue
            nlo=-kcap*G[j]+(kcap*F[j]+m[j])**2/dplus
            nhi=kcap*G[j]-(kcap*F[j]-m[j])**2/dminus
            if nlo>nhi:
                fixed+=1;continue
            if abs(scale[j])<1.e-14:
                locked+=int(not nlo<=n[j]<=nhi);continue
            limits=sorted((c2[j]+(nlo-n[j])/scale[j],c2[j]+(nhi-n[j])/scale[j]))
            lo=max(lo,limits[0]);hi=min(hi,limits[1])
        rows.append(dict(u=float(value),current_chi_second=float(c2[ids[0]]),fixed_longitudinal_or_mixed_obstruction=fixed,
            zero_response_conflicts=locked,common_second_interval=[float(lo) if np.isfinite(lo) else None,float(hi) if np.isfinite(hi) else None],
            sampled_second_only_feasible=bool(not fixed and not locked and lo<=hi)))
    return rows

def whole_rays(row,local,cloud,tau,bias,sampled_g):
    # The exact fallback bounds need no floating Gibbs solve. Sampling is reported separately.
    w=Q(row['shoulder_width']);inner=Q(row['protected_true_width']);z=Q(row['outer_column_depth'])
    zi=Q(row['vertical_cutoff_plateau']['exact']);E=Q(row['analytic_height_rhs']['exact'])
    m=Q(row['uniform_fiber_increase']['exact']);D=Q(row['whole_grafted_torus_D_upper']['exact']);rho=D/10
    loc=next(v for v in local['rows'] if Q(v['width'])==w)
    g0=Q(loc['all_label_grad_deviation']['exact'])+2*upper_sqrt(14*tau);q=E/m
    K=Q(local['K_upper']);r=Q(local['radius']);d=upper_sqrt(1+w*w);gw=w-inner;bf=abs(Q.from_float(float(bias)))
    C1=(Q(15,8)+3*bf/16)/gw;C2=(6+2*bf)/gw**2
    # In the addressed true cloud the stored numerator bounds the constructed sum
    # K*sqrt(1+w0²)+w0+r*(K'+K²+1+w0*K), hence in particular r*K'.
    with np.load(cloud,allow_pickle=False) as Z:K1=Q(int(Z['center_ss_numerator']),int(Z['error_denominator']))/r
    aa=Q(1,4);bgamma=min((1-K*K*aa**2/6)/K,Q(loc['nonlocal_curve_center_distance_lower']['exact'])/2,1/K)
    gd=upper_sqrt(1+K*K);A=K*d+w;P2=(A+upper_sqrt(A*A+4))/2
    p1=g0*d+C1*E;p2=2*d*d+(2*r+g0)*P2+2*C1*g0*d+C2*E
    base=upper_sqrt(w*w+q*q);vmin=2*r-g0-2*q
    # For the normal at the source itself use its actual root coordinate box.
    jden=1-upper_sqrt((1+K*K)*q*q+w*w);gstar=Q(0)
    if jden>0 and vmin>p1/jden:gstar=lower_sqrt(vmin*vmin-(p1/jden)**2)
    last=2*rho*(gstar-2*rho)-2*E
    winner=None;near_only=None
    for k in range(1,501):
        a=Q(k,10000)
        if a>=2*rho:break
        b=base+a
        if b>=bgamma or gd*b>=1:continue
        J=1/(1-gd*b)
        if q+J*a>=zi:continue
        B=K+b*gd+b*(K1+K*K+1);X2=(B+upper_sqrt(B*B+4*(K*K+2)))/2
        L=2+J*J*(p2+J*p1*X2)
        if a*L>=2*m:continue
        first=a*(gstar-a)-2*E
        new=dict(a=str(a),actual_tube_radius=str(b),ambient_near_Hessian_upper=str(L),
            near_margin=str(2*m-a*L),first_far_margin=str(first),second_far_margin=str(last),
            required_gstar_at_both_ends=str(max(a+2*E/a,2*rho+E/rho)))
        if near_only is None or Q(new['required_gstar_at_both_ends'])<Q(near_only['required_gstar_at_both_ends']):near_only=new
        if first>0 and last>0:winner=new;break
    return dict(strict_all_normal_rays_excluded_by_global_constants=winner is not None,strict_row=winner,
        best_directed_short_segment=near_only,directed_global_gradient_alignment_lower=str(gstar),
        sampled_gradient_alignment_min=sampled_g,global_height_abs_upper=str(E),core_normal_tube_radius_lower_open=str(bgamma),
        archived_curvature_derivative_upper=str(K1),scope='An actual global reach certificate additionally needs the principal curvature bound over all modified points.')


def fd_checks(A,s,u,base):
    out=[]
    for h,k in [(1.e-4,4.e-5),(5.e-5,2.e-5)]:
        xs=[A.shape(s+t,u)['x'] for t in (-h,h)];xu=[A.shape(s,u+t)['x'] for t in (-k,k)]
        xsu=[A.shape(s+v*h,u+t*k)['x'] for v,t in ((1,1),(1,-1),(-1,1),(-1,-1))]
        out.append(dict(hs=h,hu=k,ds=float(norm((xs[1]-xs[0])/(2*h)-base['Xs']).max()),
            du=float(norm((xu[1]-xu[0])/(2*k)-base['Xu']).max()),
            dss=float(norm((xs[0]+xs[1]-2*base['x'])/h**2-base['Xss']).max()),
            dsu=float(norm((xsu[0]-xsu[1]-xsu[2]+xsu[3])/(4*h*k)-base['Xsu']).max()),
            duu=float(norm((xu[0]+xu[1]-2*base['x'])/k**2-base['Xuu']).max())))
    return out

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('graft-return','regular-state','finite-archive','cloud','local-return','output'):ap.add_argument('--'+k,required=True)
    ap.add_argument('--ns',type=int,default=72);ap.add_argument('--nu',type=int,default=9)
    ap.add_argument('--biases',type=float,nargs='+',default=[0.]);ap.add_argument('--normal-ray-samples',type=int,default=9)
    o=ap.parse_args();dst=Path(o.output);dst.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    report=dict(rows=[])
    def save():
        report['science_ns']=time.perf_counter_ns()-start
        (dst/'return.json').write_text(json.dumps(report,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n')
    try:
        gr=json.loads(Path(o.graft_return).read_text());geo=gr['new_weight_regular_geometry'];G=gr['whole_entropic_analytic_skin']
        if sha(o.regular_state)!=geo['state_sha256'] or gr['input_addresses']['finite_archive']!=sha(o.finite_archive) or gr['input_addresses']['cloud']!=sha(o.cloud):
            raise ArithmeticError('The complete accepted graft inputs are required')
        if sha(o.local_return)!=gr['input_addresses']['local']:raise ArithmeticError('A matching directed local geometry report is required')
        local=json.loads(Path(o.local_return).read_text());report['source_graft_sha256']=sha(o.graft_return)
        if not G['entropic_analytic_closed_torus_proved']:raise ArithmeticError('No proved closed analytic parent')
        with np.load(o.regular_state,allow_pickle=False) as z:q=z['squared_radii']
        with np.load(o.finite_archive,allow_pickle=False) as z:c=z['centers']
        fr=Frames(o.cloud);S=Soft(c,q,float(Q(G['tau'])));best=None;state=None
        for row in gr['exact_true_ribbon_replacement']:
            if not row['genuine_C2_closed_torus_exactly_contains_marked_ribbon']:continue
            inner=float(Q(row['protected_true_width']));w=float(Q(row['shoulder_width']))
            tangents=(np.arange(o.nu)+.5)/o.nu;us=np.unique(np.r_[-w,-(inner+(w-inner)*tangents),np.linspace(-inner,inner,7),inner+(w-inner)*tangents,w])
            ss=(np.arange(o.ns)+.271)*fr.L/o.ns;su=np.meshgrid(ss,us,indexing='ij');s,u=[a.ravel() for a in su]
            D=float(Q(row['whole_grafted_torus_D_upper']['exact']));rho=.1*D
            for bias in o.biases:
                if abs(bias)>5:raise ValueError('Use a certified 0..1 quintic shoulder profile')
                A=Graft(fr,S,inner,w,bias);Y=A.shape(s,u);where=int(np.argmax(Y['kmax']))
                score=float(Y['kmax'][where]);ident=len(report['rows'])
                actual=dst/('shoulder_geometry_%02d.npz'%ident)
                np.savez_compressed(actual,**Y)
                item=dict(width=w,protected_width=inner,profile_bias=bias,ns=o.ns,nu_per_side=o.nu,
                    sampled_max_principal_abs=score,sampled_local_radius_over_directed_D=float(1/(D*score)),desired_rho=rho,
                    peak_label=[float(s[where]),float(u[where])],height_abs=float(abs(Y['z']).max()),
                    minimum_area=float(Y['area'].min()),normal_ray_bound=whole_rays(row,local,o.cloud,Q(G['tau']),bias,float(Y['entropy_gradient_dot_graft_normal'].min())),zero_rms=float(np.linalg.norm(Y['fullzero'])/np.sqrt(len(s))),
                    state_sha256=sha(actual),state_filename=actual.name,curvature_acceleration_at_fixed_value_and_slope=acceleration_intervals(Y,1/rho),
                    full_site_solve_residual_max=S.maxres,
                    full_site_primal_dual_gap_max=S.maxgap,all_site_restarts=S.allsite_retries)
                report['rows'].append(item);save()
                print('GRAFT_SHOULDER_GEOMETRY_SAVED '+json.dumps(item,allow_nan=False),flush=True)
                if best is None or score<best:best=score;state=actual
                # A violated normal ray on the whole old analytic skin is only a candidate;
                # an intersection might lie in the region replaced by the graft.
                ray_ids=np.unique(np.r_[where,np.argsort(Y['kmax'])[-4:],np.linspace(0,len(s)-1,7,dtype=int)])
                probes=[]
                try:
                    for sign in (-1,1):
                        for t in np.linspace(.12*rho,2*rho,o.normal_ray_samples):
                            X=Y['x'][ray_ids]+sign*t*Y['normal'][ray_ids]
                            val,_,_,_=S(X,X+.12*Y['normal'][ray_ids]);v=sign*val
                            probes.append([sign,float(t),float(v.min()),float(v.max())])
                except (ArithmeticError,np.linalg.LinAlgError) as exc:item['optional_ray_solver_block']=str(exc)
                item['old_entropy_normal_ray_probes']=probes;save()
                ids=np.unique(np.r_[where,np.linspace(0,len(s)-1,4,dtype=int)])
                try:item['same_surface_fd']=fd_checks(A,s[ids],u[ids],{k:v[ids] for k,v in Y.items()})
                except (ArithmeticError,np.linalg.LinAlgError) as exc:item['optional_fd_solver_block']=str(exc)
                item.update(full_site_solve_residual_max=S.maxres,full_site_primal_dual_gap_max=S.maxgap,all_site_restarts=S.allsite_retries)
                save();print('GRAFT_SHOULDER_ACTUAL_CHECKPOINT '+json.dumps(item,allow_nan=False),flush=True)
        if state is not None:report.update(best_state_sha256=sha(state),best_state_filename=state.name)
        report['scope']='Actual samples of the addressed Gibbs surface and the protected profile. The spline frame approximates the genuine input, and numerical samples do not bound global reach. Unchanged-skin normal-ray signs do not authorize a claim about a replaced piece.'
        save();print('GRAFT_SHOULDER_ACTUAL_RETURN '+json.dumps(report,allow_nan=False,sort_keys=True),flush=True)
    finally:print('GRAFT_SHOULDER_ACTUAL_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)

if __name__=='__main__':main()
