"""Optimize a commuting radial registration of the same fixed reference on an already solved harmonic disk."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import r940_vary_the_true_single_moving_cap_over_its_stationary_shell_at_the_fixed_thick_high_excess_metric as single


def saved_chart(ref,cfg,raw):
    n,m=int(raw['grid_n']),int(raw['grid_m'])
    v=raw['harmonic_correction']
    mesh,N=single.disk.polar_mesh(ref,n,m)
    r,t,quad,idx,B,DB=mesh
    if len(v)!=N or not bool(raw['independent']) or len(v)<2*m:
        raise ValueError('independent harmonic coordinates required')
    e=np.exp(1j*t)
    u=r*e+np.sum(B*v[idx],axis=1)
    du=np.stack((e,1j*r*e),axis=1)+np.einsum('nki,nk->ni',DB,v[idx])
    I=[];weights=[]
    for start in range(0,len(t),2000):
        s=slice(start,start+2000)
        w=single.branch.state(ref,cfg,raw['base_coefficients'],r[s],t[s])
        F=w.evaluate(raw['pose'],raw['coefficients'])[:,1:3]
        I.append(F@F.transpose(0,2,1))
    G=np.concatenate(I);area=np.sqrt(np.linalg.det(G));weights=quad*area
    _,_,ui,wi=single.disk.inner_disk(m)
    C,Cr,Ct=single.central_gradients(m);unit=ui/abs(ui)
    allu=np.r_[u,ui+C@v[:m]]
    alldu=np.vstack((du,np.stack((unit+Cr@v[:m],1j*unit+Ct@v[:m]),axis=1)))
    allg=np.concatenate((G,np.broadcast_to(np.eye(2),(len(wi),2,2))))
    if min(abs(allu))==0:raise ValueError('unresolved exact harmonic pole')
    rotated=alldu*(allu.conj()/abs(allu))[:,None]
    M=np.stack((rotated.real,rotated.imag),axis=-1)
    if np.linalg.det(M).min()<=0:raise ArithmeticError('a sampled harmonic chart is folded')
    J=np.linalg.inv(M)
    physical=J@allg@J.transpose(0,2,1)
    d=np.sqrt(np.linalg.det(physical))
    # Weak flux from physical Q1 triangles/quadrilaterals uses no new PDE solve.
    inv=np.linalg.inv(G)
    bc=np.einsum('nki,nij,nj,n->nk',DB,inv,du,weights)
    reaction=single.disk.scatter(idx,bc,N)[-m:]
    width=2*np.pi/m
    mod=np.arange(m)
    coeff=np.fft.fft(reaction/width)/m/(2./3+np.cos(mod*width)/3)
    smooth=np.fft.ifft(coeff*m)
    angles=np.exp(1j*width*mod)
    last_width=float(quad[N-2*m]*4/width)
    direct=angles-v[-2*m:-m]/last_width
    def bound(f):
        radial=f*angles.conj();p=radial.real;q=radial.imag
        if min(p)<=0:return None
        tr=p+(1+q*q)/p
        return float(max((tr+np.sqrt(np.maximum(0,tr*tr-4)))/2))
    interior=float(np.linalg.eigvalsh(physical/d[:,None,None])[:,-1].max())
    trace=dict(full_shear_samples=interior,outer_reaction_shear=bound(smooth),outer_strong_shear=bound(direct),
        reaction_dirichlet_trace_disagreement=float(abs(smooth-direct).max()),strong_pmin=float((direct*angles.conj()).real.min()),
        weak_pmin=float((smooth*angles.conj()).real.min()),final_radial_element_width=last_width,
        maximum_harmonic_r=float(abs(allu).max()),world_area=float(np.sum(np.r_[weights,wi])))
    return np.log(abs(allu)),physical,d,np.r_[weights,wi],trace


class CommutingMap:
    """The same material relabel at all times. Its analytic first and second derivatives act in the adjoint."""
    def __init__(self,path,physical_digest=None):
        from fractions import Fraction
        data=np.load(path)
        if physical_digest is not None and str(data['physical_coefficients'])!=physical_digest:
            raise ValueError('radial registration was fitted to a different physical world')
        knots=data['knots'];co=data['coefficients']
        if np.any(co[:3]!=co[0]) or np.any(co[-3:]!=0):
            raise ValueError('the center and outer extensions need matching two-jets')
        Q=lambda x:Fraction.from_float(float(x))
        self.minimum=min(1+3*(Q(co[i+1])-Q(co[i]))/(Q(knots[i+4])-Q(knots[i+1]))
                         for i in range(len(co)-1))
        if self.minimum<Fraction(19,100):raise ValueError('radial material map loses its certified margin')
        self.curve=BSpline(knots,co,3)
        self.lo,self.hi=knots[0],knots[-1]
        self.sha256=hashlib.sha256(path.read_bytes()).hexdigest()

    def apply(self,u,grad):
        r=abs(u);unit=np.divide(u,r,out=np.ones_like(u),where=r>0)
        x=np.log(np.maximum(r,1.e-300));xx=np.clip(x,self.lo,self.hi)
        scale=np.exp(self.curve(xx));inside=(x>self.lo)&(x<self.hi)
        a=self.curve(xx,1)*inside;b=self.curve(xx,2)*inside
        eg=(unit[:,None].conj()*grad).real
        def first(v):
            return scale*(v+a*unit*(unit.conj()*v).real)
        vg=scale[:,None]*(grad+(a*unit)[:,None]*eg)
        def adjoint(uc,gc):
            ef=(unit[:,None].conj()*gc).real
            cross=(grad.conj()*gc).real
            second=(a[:,None]*(unit[:,None]*cross+grad*ef+gc*eg)
                    +(a*a+b-2*a)[:,None]*unit[:,None]*eg*ef)
            acc=first(uc)+np.divide(scale,r,out=np.zeros_like(r),where=inside)*second.sum(axis=1)
            return acc,scale[:,None]*(gc+(a*unit)[:,None]*ef)
        return scale*u,vg,adjoint


class Registration:
    def __init__(self,x,metric,g,d,weights,spans):
        self.x=x;self.metric=metric;self.g=g;self.d=d;self.logd=np.log(d)
        self.P=g[:,0,0];self.S=g[:,1,1];self.weight=weights/weights.sum()
        lo,hi=-8.,-.004
        self.knots=np.r_[[lo]*3,np.linspace(lo,hi,spans+1),[hi]*3]
        count=len(self.knots)-4
        # Equal first three coefficients extend constantly to x=-infinity. Last three vanish.
        L=np.zeros((count,count-5));L[:3,0]=1.
        for i in range(3,count-3):L[i,i-2]=1.
        self.L=L
        f=BSpline(self.knots,L,3)
        self.B=csr_matrix(f(np.clip(x,lo,hi)))
        D=f(np.clip(x,lo,hi),1);D[(x<lo)|(x>hi)]=0
        self.Bx=csr_matrix(D)
        self.deriv=3*np.diff(L,axis=0)/(self.knots[4:-1]-self.knots[1:-4])[:,None]
    def eval(self,w):
        delta=self.B@w;l=1+self.Bx@w
        y=self.x+delta
        if min(l)<=0:raise ArithmeticError('radial map lost orientation')
        s=np.exp(2*y);h,dr=self.metric.value(s)
        a=self.logd-h-2*delta-np.log(l)
        X=(self.P/l+l*self.S)/(2*self.d)
        b=np.arccosh(np.maximum(1.,X))
        low=np.exp(a-b);high=np.exp(a+b)
        upper=high-1;lower=1-low
        top=int(np.argmax(upper));bot=int(np.argmax(lower))
        return dict(peak=float(max(upper[top],lower[bot])),spectrum=[float(low[bot]),float(high[top])],
           log_rms=float(np.sqrt(2*self.weight@(a*a+b*b))),radius_bounds=[float(np.exp(self.x[bot])),float(np.exp(self.x[top]))],
           positive_log_derivative=float(min(1+self.deriv@w))), (low,high,l,dr,s,b,X)
    def rows(self,u,ids,upper):
        low,high,l,dr,s,b,X=(z[ids] for z in u)
        bb=self.B[ids].toarray();dd=self.Bx[ids].toarray()
        da=(-2.-2*s*dr)[:,None]*bb-dd/l[:,None]
        denom=np.sqrt(np.maximum(0.,X*X-1))
        db=np.divide((self.S[ids]-self.P[ids]/l**2)/(2*self.d[ids]),denom,
                     out=np.zeros(len(ids)),where=denom>1e-9)
        return (high if upper else -low)[:,None]*(da+(1 if upper else -1)*db[:,None]*dd)


def fit(reg,iterations):
    w=np.zeros(reg.L.shape[1]);tr=.05;old,values=reg.eval(w);start=old.copy();log=[]
    x=reg.x
    bins=np.minimum(47,np.maximum(0,np.floor((x+8)*6).astype(int)))
    saved=[set(),set()]
    for step in range(iterations):
        rows=[];rhs=[]
        for side,measures in enumerate((1-values[0],values[1]-1)):
            ix=set(np.argsort(measures)[-90:].tolist())|saved[side]
            for j in range(48):
                bb=np.flatnonzero(bins==j)
                if len(bb):ix.update(bb[np.argsort(measures[bb])[-4:]].tolist())
            ix=np.asarray(sorted(ix));d=reg.rows(values,ix,bool(side))
            rows.append(np.c_[d,-np.ones(len(ix))]);rhs.append(-measures[ix])
        der=reg.deriv
        rows.append(np.c_[-der,np.zeros(len(der))]);rhs.append(.8+der@w)
        opt=linprog(np.r_[np.zeros(len(w)),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                    bounds=[(-tr,tr)]*len(w)+[(0,None)],method='highs')
        if not opt.success:raise ArithmeticError(opt.message)
        accepted=False
        for j in range(15):
            step_len=.67**j;trial=w+step_len*opt.x[:-1]
            new,other=reg.eval(trial)
            for side,vv in enumerate((1-other[0],other[1]-1)):
                saved[side].update(np.argpartition(vv,-8)[-8:].tolist())
            if new['peak']<old['peak']-2e-9:
                log.append([step+1,step_len,opt.fun,new['peak']])
                w,old,values=trial,new,other;accepted=True;break
        tr=min(.11,tr*1.2) if accepted else tr*.46
        if tr<1e-5:break
    return w,start,old,log


def main():
    cp,rp,fp,dest=map(Path,sys.argv[1:]);dest.mkdir(exist_ok=True)
    cfg=json.loads(cp.read_text());raw=np.load(fp)
    combined=hashlib.sha256(raw['pose'].tobytes()+raw['coefficients'].tobytes()+raw['base_coefficients'].tobytes()).hexdigest()
    if combined!=str(raw['physical_coefficients_sha256']) or int(raw['grid_n'])!=cfg['independent_mesh'][0]:
        raise ValueError('stored chart and physical parent identity')
    ref=single.disk.FastProfile(rp,cfg['reference_parameters'])
    x,g,d,weights,trace=saved_chart(ref,cfg,raw)
    metric=single.HighExcessDensity(ref.true)
    reg=Registration(x,metric,g,d,weights,cfg['registration_spans'])
    w,initial,final,log=fit(reg,cfg['registration_iterations'])
    original=json.loads(str(raw['harmonic']))
    if abs(initial['peak']-original['actual_world_over_target_sup'])>5e-8:
        raise ArithmeticError(f'full independent bank did not reproduce the saved metric error: {initial}')
    proof_margin=min(1+reg.deriv@w)
    if proof_margin<.19999999:raise ArithmeticError('global spline derivative controls')
    # On a true reflection-symmetric physical disk, reflected polar pairs force this floor.
    labels=abs(g[:,0,1])/np.sqrt(g[:,0,0]*g[:,1,1]);worst=int(np.argmax(labels))
    result=dict(parent=hashlib.sha256(fp.read_bytes()).hexdigest(),physical=combined,grid=[int(raw['grid_n']),int(raw['grid_m'])],
        area_stations=len(x),initial=initial,final=final,accepted=len(log),mirror_shear_samples=float(labels[worst]),
        mirror_foot_radius=float(np.exp(x[worst])),canonical_harmonic_flux=trace)
    print('SAME_WORLD_SAME_ROTATION_FIXED_REFERENCE_RADIAL_REGISTRATION',json.dumps(result),flush=True)
    np.savez_compressed(dest/'actual-commuting-radial-registration-of-the-returned-single-lid.npz',
        knots=reg.knots,coefficients=reg.L@w,parameters=w,physical_coefficients=combined,result=json.dumps(result),
        continued_full_bank_history=np.asarray(log))
    (dest/'receipt.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()
