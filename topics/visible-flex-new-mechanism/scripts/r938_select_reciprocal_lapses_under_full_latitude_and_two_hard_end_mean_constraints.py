"""Choose genuinely new reciprocal lapses with full-interval curvature/mean gates on two paid whole images."""
import json,sys,time,hashlib,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric import (
    LapseClock,LapseRay,arrays,verify,plain,Core,orthogonal_frame,endpoint_projection,TAU)

def trim(a):
    a=list(a)
    while len(a)>1 and not a[-1]:a.pop()
    return a

def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]+=x
    return trim(c)

def scale(a,t):return trim([x*t for x in a])

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)

def power(a,n):
    c=[F(1)]
    for _ in range(n):c=mul(c,a)
    return c

def deriv(a):return [F(i)*x for i,x in enumerate(a)][1:] or [F(0)]

def bern(a,n=None):
    n=len(a)-1 if n is None else n
    return [sum((a[i]*F(math.comb(k,i),math.comb(n,i)) for i in range(min(k,len(a)-1)+1)),F(0)) for k in range(n+1)]

def sqrt_interval(x):
    x=F(x)
    if x<0:raise ValueError('Negative directed square root')
    y=math.sqrt(float(x));lo=hi=F(y)
    while lo*lo>x:y=math.nextafter(float(lo),-math.inf);lo=F(y)
    while hi*hi<x:y=math.nextafter(float(hi),math.inf);hi=F(y)
    return lo,hi

def basis_polys(knots,left,right):
    t=list(map(F,knots));mid=(left+right)/2;xx=[left,right-left]
    p=[[F(int(t[i]<=mid<t[i+1]))] for i in range(len(t)-1)]
    for degree in range(1,4):
        nxt=[]
        for i in range(len(t)-degree-1):
            z=[F(0)]
            if t[i+degree]>t[i]:
                z=add(z,mul(scale(add(xx,[-t[i]]),1/(t[i+degree]-t[i])),p[i]))
            if t[i+degree+1]>t[i+1]:
                z=add(z,mul(scale(add([t[i+degree+1]],scale(xx,-1)),1/(t[i+degree+1]-t[i+1])),p[i+1]))
            nxt.append(z)
        p=nxt
    return p[3:-3]

class ReciprocalClock(LapseClock):
    def __init__(self,row,state,cfg):
        super().__init__(row,state,cfg)
        jt=np.r_[[self.cut]*4,np.asarray(cfg['inverse_lapse_interior_knots']),[1.]*4]
        self.js=BSpline(jt,np.eye(len(jt)-4),3);self.jn=self.js.c.shape[1]-6
        self.jcontrol=np.zeros(self.jn)
        self.knots=np.unique(np.sqrt(np.r_[self.qs.t,jt]))
        self.radial_breaks=np.r_[0.,self.knots]
        self.gauss=np.polynomial.legendre.leggauss(cfg['clock_quadrature'])
    def jbasis(self,x,d=0):
        x=np.asarray(x)
        v=self.js(np.clip(x,self.cut,1),nu=d)[...,3:-3]
        return np.where(((x>self.cut)&(x<1))[...,None],v,0.)
    def jjet(self,x):
        return tuple((1. if k==0 else 0.)+self.jbasis(x,k)@self.jcontrol for k in range(3))
    def hjet(self,x):
        j,d,dd=self.jjet(x)
        return 1/j,-d/j**2,2*d*d/j**3-dd/j**2
    def affine_K(self,x):
        x=np.asarray(x);q,d,dd=self.jet(x)
        K=4*(q*(d+x*dd)-x*d*d);D=q*(q-2*x*d)
        return K,K[...,None]*self.jbasis(x)-D[...,None]*self.jbasis(x,1)
    def arclength(self,r):
        r=np.atleast_1d(r);nodes,w=self.gauss;ans=np.zeros_like(r,dtype=float)
        for left,right in zip(self.radial_breaks[:-1],self.radial_breaks[1:]):
            a=np.minimum(r,left);b=np.minimum(r,right);half=(b-a)/2
            y=(a+b)[:,None]/2+half[:,None]*nodes
            ans+=half*np.sum(w*self.lapse(y)/self.jet(y*y)[0],axis=-1)
        return ans

def qpoly(g,left,right):
    xx=[left,right-left];w=1-F(g.cut);y=scale(add(xx,[-F(g.cut)]),1/w)
    q=add([F(g.a)],scale(xx,F(g.b)))
    for k,c in zip((5,6,7),g.co):q=add(q,scale(power(y,k),F(float(c))))
    for b,c in zip(basis_polys(g.qs.t,left,right),g.qcontrol,strict=True):
        q=add(q,scale(b,F(float(c))))
    return q

def exact_cone(g,cfg):
    started=time.perf_counter_ns();B=F(str(cfg['curvature_bound']))
    knots=sorted(set(map(F,np.r_[g.qs.t,g.js.t])))
    cells=[];A=[];b=[];pouter=1/sum(qpoly(g,knots[-2],knots[-1]))
    for lo,hi in zip(knots[:-1],knots[1:]):
        for part in range(cfg['polynomial_subdivisions']):
            a=lo+(hi-lo)*F(part,cfg['polynomial_subdivisions'])
            z=lo+(hi-lo)*F(part+1,cfg['polynomial_subdivisions']);width=z-a
            xx=[a,width];q=qpoly(g,a,z);qx=scale(deriv(q),1/width);qxx=scale(deriv(qx),1/width)
            Kq=scale(add(mul(q,add(qx,mul(xx,qxx))),scale(mul(xx,mul(qx,qx)),-1)),4)
            D=mul(q,add(q,scale(mul(xx,qx),-2)))
            jb=basis_polys(g.js.t,a,z)
            kp=[add(mul(v,Kq),scale(mul(D,scale(deriv(v),1/width)),-1)) for v in jb]
            degree=max([len(Kq),*[len(v) for v in kp]])-1
            k0=bern(Kq,degree);km=list(map(list,zip(*[bern(v,degree) for v in kp],strict=True)))
            qb=bern(q);qlo,qhi=min(qb),max(qb)
            if qlo<=0:raise ValueError('Exact q positivity not certified')
            pl=sqrt_interval(a)[0]/qhi;pu=sqrt_interval(z)[1]/qlo
            tv=F(cfg['shoulder_variation_lower'])+max(F(0),pl-pouter,pouter-pu)
            limit=min(B*B,B*(1+B*tv)/pu)
            record=dict(a=a,b=z,k0=k0,km=km,q_bounds=(qlo,qhi),P_bounds=(pl,pu),K_upper=limit)
            cells.append(record)
            for c,row in zip(k0,km,strict=True):
                A.append(list(map(float,row)));b.append(float(limit-c)-cfg['coefficient_safety'])
                A.append([-float(v) for v in row]);b.append(float(B*B+c)-cfg['coefficient_safety'])
    return np.asarray(A),np.asarray(b),cells,dict(cells=len(cells),rows=len(A),degree=max(len(x['k0'])-1 for x in cells),
        construction_ns=time.perf_counter_ns()-started,
        meaning='Exact rational polynomial pieces and Bernstein curvature coefficients. The upper cap also implies the whole-latitude waist mean inequality by a lower bound for TV. LP rows are rounded, and every returned binary coefficient is recertified exactly.')

def certify(c,cells,cfg):
    B=F(str(cfg['curvature_bound']));co=list(map(lambda x:F(float(x)),c))
    worst_upper=None;worst_lower=None;worst_site=None
    for cell in cells:
        vals=[k+sum((a*x for a,x in zip(row,co,strict=True)),F(0)) for k,row in zip(cell['k0'],cell['km'],strict=True)]
        up=max(vals)-cell['K_upper'];lo=-B*B-min(vals)
        if worst_upper is None or up>worst_upper:worst_upper=up;worst_site=(float(cell['a']),float(cell['b']))
        worst_lower=lo if worst_lower is None else max(worst_lower,lo)
    positive=1+min([F(0),*co]);bound_upper=1+max([F(0),*co])
    return dict(passes=bool(worst_upper<=0 and worst_lower<=0 and positive>0),
        maximum_upper_Bernstein_excess=float(worst_upper),maximum_lower_Bernstein_excess=float(worst_lower),
        worst_upper_cell=worst_site,positive_j_lower=float(positive),positive_j_upper=float(bound_upper),
        upper_excess_exact=str(worst_upper),lower_excess_exact=str(worst_lower),
        meaning='Exact dyadic returned coefficients; entire annulus certified by rational Bernstein inequalities. The constant analytic core is unchanged. This does not certify immersion, Gauss-Codazzi solvability or reach.')

def mean_constraints(g,cfg,pose):
    B=cfg['curvature_bound'];knots=np.unique(np.r_[g.qs.t,g.js.t])
    xx=np.unique(np.r_[knots,*[np.linspace(a,b,cfg['mean_subdivisions']+1) for a,b in zip(knots[:-1],knots[1:])]])
    p=g.geometry(np.sqrt(xx))[0];m=len(xx);n=g.jn;rows=[];rhs=[]
    def row(j=None):
        return np.zeros(n+m)
    K0,KA=g.affine_K(xx)
    for i in range(m):
        v=row();v[:n]=p[i]*KA[i];v[n+i]=-B;rows.append(v);rhs.append(-p[i]*K0[i])
    integrals=[]
    for order in cfg['mean_quadratures']:
        nodes,weights=np.polynomial.legendre.leggauss(order)
        x=(xx[:-1,None]+xx[1:,None])/2+(xx[1:,None]-xx[:-1,None])*nodes/2
        w=(xx[1:,None]-xx[:-1,None])*weights/2
        q,d,_=g.jet(x);v=1-2*x*d/q;k,A=g.affine_K(x)
        tv=np.sum(w*abs(v)/(2*np.sqrt(x)*q),axis=1)
        factor=w*abs(v)/(2*q*q)
        a0=np.sum(factor*(B+k/B),axis=1);ac=np.sum(factor[...,None]*A/B,axis=1)
        dfactor=w*abs(v)/(2*x)
        d0=np.sum(dfactor*(B-k/B),axis=1);dc=-np.sum(dfactor[...,None]*A/B,axis=1)
        integrals.append((tv,a0,ac,d0,dc))
    tv,a0,ac,d0,dc=integrals[-1]
    for i in range(m-1):
        v=row();v[n+i+1]=1;v[n+i]=-1
        for sign in (-1.,1.):rows.append(sign*v);rhs.append(B*tv[i])
        v=row();v[n+i+1]=p[i+1];v[n+i]=-p[i]
        for sign in (-1.,1.):
            z=sign*v;z[:n]-=ac[i];rows.append(z);rhs.append(a0[i])
        v=row();v[n+i+1]=1/p[i+1];v[n+i]=-1/p[i]
        for sign in (-1.,1.):
            z=sign*v;z[:n]-=dc[i];rows.append(z);rhs.append(d0[i])
    aa,bb,cut=map(F,(g.a,g.b,g.cut));ph=F(float(pose['h']))
    sine=sqrt_interval(4*aa*bb*cut/(aa+bb*cut)**2)
    M=sqrt_interval(1+(1/ph**2-1)/(1-4*aa*bb*cut/(aa+bb*cut)**2))
    core_low=sine[0];core_high=sine[1]*(M[1]+1/M[0])/2
    bounds=[(0.,B*float(v)) for v in p]
    bounds[0]=(float(core_low),float(core_high))
    bounds[-1]=(1-B*float(cfg['shoulder_variation_upper']),1+B*float(cfg['shoulder_variation_upper']))
    delta=[max(float(np.max(abs(a-b),initial=0.)) for a,b in zip(integrals[0],integrals[-1],strict=True))]
    return np.asarray(rows),np.asarray(rhs),bounds,xx,dict(nodes=m,
        core_J_exact=[str(core_low),str(core_high)],core_J=[float(core_low),float(core_high)],
        shoulder_J=bounds[-1],quadrature_difference=delta,
        meaning='One coherent negative-II branch uses positive J=-P mean(ell); discrete dual-end Codazzi, PJ trace and J/P deviator budgets. Core endpoint window is directed rational/square-root; interior integrals are independent numerical diagnostics, not continuous feasibility or exclusion certificates.')

def original_gram(held,state,g):
    hsp=BSpline(state['lapse_knots'],np.r_[np.zeros(3),state['lapse_control'],np.zeros(3)],3)
    result=[]
    for d in held:
        x=d['r']**2
        h=1+np.where((x>g.cut)&(x<1),hsp(np.clip(x,g.cut,1)),0.)
        M=d['gram'].copy();M[...,0,0]*=h[:,None];M[...,0,1]*=np.sqrt(h)[:,None];M[...,1,0]=M[...,0,1]
        result.append(dict(r=d['r'],u=d['u'],gram=M,jbasis=g.jbasis(x)))
    return result

def j_intervals(M,eps):
    E,F0,A=M[...,0,0],M[...,0,1],M[...,1,1]
    up=1+eps-A
    if np.min(up)<=0:return None
    hlo=np.max((E+F0*F0/up)/(1+eps),axis=1)
    if np.min(hlo)<=0:return None
    if eps>=1:return np.zeros_like(hlo),1/hlo
    down=A-(1-eps)
    if np.min(down)<=0:return None
    hhi=np.min((E-F0*F0/down)/(1-eps),axis=1)
    if np.min(hhi)<=0 or np.any(hhi<hlo):return None
    return 1/hhi,1/hlo

def solve_world(g,world,conic,mean,cfg,save_step):
    CA,Cb,cells,_=conic;MA,Mb,Jbounds,xx,mread=mean;n=g.jn;m=len(xx)
    base=vstack((hstack((csr_matrix(CA),csr_matrix((len(Cb),m)))),csr_matrix(MA)),format='csr')
    target=np.r_[Cb,Mb];bounds=[tuple(cfg['j_coefficient_bounds'])]*n+Jbounds
    matrices=np.vstack([d['jbasis'] for d in world]);zero=csr_matrix((len(matrices),m))
    plus=hstack((csr_matrix(matrices),zero));A=vstack((base,plus,-plus),format='csr')
    objective=np.r_[np.full(n,1e-6),np.zeros(m)]
    def evaluate(eps):
        intervals=[j_intervals(d['gram'],eps) for d in world]
        if any(t is None for t in intervals):return None,dict(error=eps,feasible=False,angular_or_Loewner_interval=False)
        lo=np.concatenate([t[0] for t in intervals]);hi=np.concatenate([t[1] for t in intervals])
        sol=linprog(objective,A_ub=A,b_ub=np.r_[target,hi-1,1-lo],bounds=bounds,method='highs',
            options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        report=dict(error=eps,feasible=bool(sol.success),status=sol.message)
        if sol.success:report['maximum_float_constraint_excess']=float(np.max(A@sol.x-np.r_[target,hi-1,1-lo]))
        save_step(report)
        return sol.x.copy() if sol.success else None,report
    lower=max(float(np.max(abs(d['gram'][...,1,1]-1))) for d in world)+1e-10
    upper=cfg['initial_error_upper'];proposal,report=evaluate(upper)
    if proposal is None:return None,dict(finite_class_infeasible_at_upper=upper,angular_floor=lower,scope='This is not a proof against all target metrics.')
    for _ in range(cfg['new_bisections']):
        mid=(lower+upper)/2;value,report=evaluate(mid)
        if value is None:lower=mid
        else:upper=mid;proposal=value
    # Give the exact-rational certificate room independent of HiGHS feasibility tolerances.
    return proposal,dict(finite_error_bracket=[lower,upper],angular_floor=max(float(np.max(abs(d['gram'][...,1,1]-1))) for d in world),mean=mread,
        mean_node_J=proposal[n:].tolist(),mean_node_x=xx.tolist())

def target_read(g,world):
    ans=[]
    for d in world:
        j=g.jjet(d['r']**2)[0];M=d['gram'].copy();M[...,0,0]*=j[:,None]
        M[...,0,1]*=np.sqrt(j)[:,None];M[...,1,0]=M[...,0,1]
        e=np.max(abs(np.linalg.eigvalsh(M)-1),axis=-1);a,b=np.unravel_index(np.argmax(e),e.shape)
        ans.append(dict(error=float(e[a,b]),r=float(d['r'][a]),u=float(d['u'][b])))
    return dict(maximum=max(x['error'] for x in ans),independent=ans)

def record(path):
    with path.open('rb') as f:return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());rim,prior,states,out=map(Path,sys.argv[2:6])
    out.mkdir(exist_ok=True);started=time.perf_counter_ns()
    doc=dict(status='entered',worlds=[],old_PDE=0,old_FFT=0,old_shape_directions=0,old_shape_trials=0,old_lapse_LP=0,old_diagonal_solves=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        verify(prior/cfg['paid_core_summary']['name'],cfg['paid_core_summary'])
        verify(rim/cfg['shoulder_rim']['name'],cfg['shoulder_rim'])
        metadata=json.loads((prior/cfg['paid_core_summary']['name']).read_bytes())
        row=metadata['new_metric_windows'][cfg['take_profile']]
        seeds=[d for d in metadata['new_world_seeds'] if d['pose']['profile']==cfg['take_profile'] and d['actual']['valid']]
        pose=min(seeds,key=lambda d:d['actual']['score'])['pose']
        donor=arrays(rim/cfg['shoulder_rim']['name']);u=donor['material_u'];left=donor['full_shoulder_nine']
        if len(u)!=512 or left.shape!=(3,3,512,3):raise ValueError('Hard rim schema changed')
        doc['paid_core_pose']=pose;conic=mean=None;first_state=None
        for index,entry in enumerate(cfg['worlds']):
            folder=states/entry['folder'];verify(folder/entry['state']['name'],entry['state'])
            for f in entry['held']:verify(folder/f['name'],f)
            state=arrays(folder/entry['state']['name']);held=[arrays(folder/f['name']) for f in entry['held']]
            g=ReciprocalClock(row,state,cfg)
            if first_state is None:
                first_state=state;conic=exact_cone(g,cfg);mean=mean_constraints(g,cfg,pose);doc['continuous_cone']=conic[-1]
            else:
                for key in ('clock_knots','clock_control','lapse_knots','lapse_control','base_abc','base_co'):
                    if not np.array_equal(state[key],first_state[key]):raise ValueError('The two retained targets differ at '+key)
            base=original_gram(held,state,g)
            rec=dict(label=entry['label'],incoming=entry['state'],new_programs=[])
            doc['worlds'].append(rec);save()
            def step(v):rec['new_programs'].append(v);save()
            proposal,fit=solve_world(g,base,conic,mean,cfg,step);rec['fit']=fit;save()
            if proposal is None:continue
            g.jcontrol=proposal[:g.jn].copy();rec['whole_interval_certificate']=certify(g.jcontrol,conic[2],cfg)
            rec['target_Gram']=target_read(g,base);rec['inverse_lapse_control']=g.jcontrol.tolist()
            rr=np.unique(np.r_[np.linspace(0,1,4097),g.knots]);K0,KA=g.affine_K(rr*rr)
            direct=g.geometry(rr)[2];affine=K0+KA@g.jcontrol
            rec['new_reciprocal_K_identity_error']=float(np.max(abs(direct-affine)))
            if rec['new_reciprocal_K_identity_error']>2e-9:raise ValueError('Reciprocal curvature identity failed')
            ir=int(np.argmax(abs(direct)));rec['sampled_K_peak']=dict(value=float(direct[ir]),r=float(rr[ir]))
            if not rec['whole_interval_certificate']['passes']:
                rec['status']='exact_returned_coefficients_failed_cone';save();continue
            p0=float(g.geometry(np.array([1.]))[0][0]);r0=np.sqrt(g.cut);p1=float(g.geometry(np.array([r0]))[0][0])
            T0,e0,_=orthogonal_frame(left[1,0],left[0,1]/p0)
            core=Core(g,pose['H'],pose['h'],pose['psi'],pose['twist'])
            ray=LapseRay(g,cfg['clock_quadrature']);check=LapseRay(g,cfg['held_clock_quadrature'])
            rec['new_diagonals']=[]
            for off in cfg['offsets']:
                cr=ray.solve(TAU*off/512);item=dict(offset=off,clock=cr,independent_clock=check.solve(TAU*off/512))
                rec['new_diagonals'].append(item)
                if not cr['available']:save();continue
                Z=core.physical(np.array([r0]),np.mod(u+TAU*off/512,TAU))[:,0]
                T1,e1,_=orthogonal_frame(Z[1],Z[2]/p1);c,L=cr['c'],cr['length']
                A=np.sqrt(1-(c/p0)**2)*T0+(c/p0)*e0;B=np.sqrt(1-(c/p1)**2)*T1+(c/p1)*e1
                item['budget']=endpoint_projection(Z[0]-left[0,0],A,B,L,cfg['curvature_bound'],u,cfg['support_iterations']);save()
            gaps=[r['budget']['winner']['excess'] for r in rec['new_diagonals'] if 'budget' in r]
            rec['finite_endpoint_admission']=len(gaps)==len(cfg['offsets']) and max(gaps)<cfg['diagonal_tolerance']
            rec['meridian_length']=ray.data(0.)[1]
            # Old lapse keys are intentionally removed so a future caller cannot silently use the retired h.
            saved={k:v for k,v in state.items() if k not in ('lapse_knots','lapse_control')}
            saved.update(inverse_lapse_knots=g.js.t,inverse_lapse_control=g.jcontrol,
                target_representation=np.array('reciprocal_squared_lapse'),mean_x=mean[3],mean_J=proposal[g.jn:],
                prior_lapse_knots=state['lapse_knots'],prior_lapse_control=state['lapse_control'])
            path=out/('new-reciprocal-lapse-on-whole-world-'+str(index)+'.npz');np.savez_compressed(path,**saved)
            rec['new_target_and_same_position']=record(path)
            rec['held_new_targets']=[]
            for k,(old,bare) in enumerate(zip(held,base,strict=True)):
                j=g.jjet(old['r']**2)[0];M=bare['gram'].copy();M[...,0,0]*=j[:,None]
                M[...,0,1]*=np.sqrt(j)[:,None];M[...,1,0]=M[...,0,1]
                data=dict(old);data['gram']=M
                data['s']=old['s'][-1]+g.arclength([1.])[0]-g.arclength(old['r'])
                path=out/('same-whole-image-new-reciprocal-target-'+str(index)+'-'+str(k)+'.npz')
                np.savez_compressed(path,**data);rec['held_new_targets'].append(record(path))
            rec['status']='new_target_selected_and_whole_physical_image_unchanged';save()
        doc['status']='new_reciprocal_target_selection_complete'
        doc['scope']='Each target is genuinely new. Exact Bernstein gates certify q and j positivity, K bounds, and a stronger full-latitude waist-mean bound for the finite dyadic profile. Dual-end integrated mean and tilted directions are finite/numerical screens. No old shape is altered; all physical curvature, normals, diameter and pair penetrations of each distinct incoming world remain those already measured. No true-donor transfer or complete isometric thick carrier is claimed.'
    finally:
        save()
        print('SMALL_CORE_RECIPROCAL_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)

if __name__=='__main__':main()
