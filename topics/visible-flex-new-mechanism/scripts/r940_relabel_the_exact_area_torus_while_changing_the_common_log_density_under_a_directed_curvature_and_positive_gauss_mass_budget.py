"""Fit a registered common density with an area-normalized two-step world.

In the material spectrum the same physical A0 cancels exactly from numerator
and denominator. Area quadrature remains for each *raw* world surface and for
the common conformal factor. Both endpoint witness labels are kept through
the exact seventeen-point kernel.
"""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from flint import arb,ctx
from canonical_joint_normal import material,report
from complete_registered_tensor import spatial,Controls
from actual_coupled_area_physics import Whole,patches_at
from registered_period_return import chart,mix,patches,spline
from all_time_embedded_reference import exact_lip
from realizable_quartic_initial_comparison import unpack,selected

FREQ=np.array([[1,0],[0,1],[1,-1],[1,1],[2,0],[0,2]],dtype=int)

def modes(z):
    phase=2*np.pi*(z@FREQ.T);C=np.cos(phase);S=np.sin(phase)
    return np.column_stack((C,S)),np.concatenate((-S[:,:,None]*FREQ[None],C[:,:,None]*FREQ[None]),axis=1)*(2*np.pi)

def signed_bound(u,B,logc,old,area):
    def ar(x):
        q=Fraction(float(x));return arb(q.numerator)/q.denominator
    a,b,c=ar(B[0,0]),(ar(B[0,1])+ar(B[1,0]))/2,ar(B[1,1])
    det=a*c-b*b
    weights=[(c*i*i-2*b*i*j+a*j*j)/det for i,j in FREQ.tolist()]
    k=np.array([abs(ar(v)) for v in u],object).reshape(2,-1)
    osc=2*sum(k.ravel())
    coefficient=arb(old['lower_scaling'].strip('[]'))*ar(logc.min()).exp()
    lap=4*arb.pi()**2*sum(w*v for w,v in zip(weights,k.sum(axis=0)))/coefficient
    K=osc.exp()*(arb(old['true_gauss_magnitude_upper'].strip('[]'))+lap/2)
    pos=arb(old['positive_gauss_integral_lower'].strip('[]'))-ar(area)*lap/2
    return bool(K<arb(142)/10 and pos>4*arb.pi()),str(K.upper()),str(pos.lower()),str(lap.upper())

class Dens:
    def __init__(self,p):
        f=Whole(p);self.f=f
        sol=np.load(p/'real_area_normalized_bounded_torus_with_fixed_curvature_compatible_intrinsic_tensor.npz')
        self.times,self.physical=sol['time'],sol['control']
        self.spec=list(zip(*(sol[v] for v in ('kind','center','direction','quadratic_axis','width','axis'))))
        self.pc=patches(f.log[None,:,:,None])[0]/14400
        self.base=f.B;self.shape=(7,9);self.ctrl=Controls(f.w.at['anchors'],self.shape,(1,1),9)
        self.nc=2*np.prod(self.shape);self.n=self.ctrl.nm+self.nc+2*len(FREQ)
        grid=material((111,119),.713);self.rootdet=np.sqrt(np.linalg.det(self.base))
        self.area_log=spline(grid,self.pc,False)[:,0];self.area_mode=modes(grid)[0]

    def area(self,u):
        vals=np.exp(self.area_log+self.area_mode@u);a=vals.mean()
        return self.rootdet*a,(vals@self.area_mode)/(len(vals)*a)

    def components(self,x):
        ctrl=self.ctrl
        fields=ctrl.fields(np.r_[x[:ctrl.nm],np.zeros(3)])[0]
        return fields,x[ctrl.nm:ctrl.nm+self.nc].reshape(-1,2),x[-2*len(FREQ):]

    def approved(self,x):
        fields,c,u=self.components(x)
        return self.ctrl.lip(fields+c)<.75 and signed_bound(u,self.base,self.f.log,self.f.cert,self.f.reference_binary_area)[0]

    def collect(self,ts,shape,offset):
        q=material(shape,offset);data=[];f=self.f;w=f.w
        for t in ts:
            W=patches_at(f.raw(t,q),mix(t,self.times,self.physical),self.spec)
            T=W[:,1:3];A=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
            u,J=chart(q,mix(t,w.f.tp,w.f.R));u=(u-mix(t,w.f.tp,w.f.offset))%1
            V,Vx,Vy=spatial(u,f.cs.shape);c=mix(t,f.cs.tem,f.C);z=(u+V@c)%1
            J=(np.eye(2)+np.stack((Vx@c,Vy@c),axis=-1))@J
            rt=np.linalg.solve(J.transpose(0,2,1),T);G=rt@rt.transpose(0,2,1)
            data.append((float(t),z,G/A,float(A)))
        return data

    def price(self,nodes,x,grad=False,fixed=None):
        fields,c,u=self.components(x);Ar,mu=self.area(u);allv=[];values=[];rows=[];ids=[]
        for pk,(t,z,G,Araw) in enumerate(nodes):
            nt=len(fields)-1;j=min(int(t*nt),nt-1);v=t*nt-j
            C=c+(1-v)*fields[j]+v*fields[j+1]
            B,Bx,By=spatial(z,self.shape);point=(z+B@C)%1;J=np.eye(2)+np.stack((Bx@C,By@C),axis=-1)
            old,oldD=spline(point,self.pc);trig,trigD=modes(point)
            rho=np.exp(old[:,0]+trig@u)/Ar;M=J.transpose(0,2,1)@self.base@J
            h=rho[:,None,None]*M;R=np.linalg.inv(np.linalg.cholesky(h))
            ev,V=np.linalg.eigh(R@G@R.transpose(0,2,1))
            allv.append([t,ev[:,0].min(),ev[:,1].max()]);active=[]
            if not grad:continue
            V=R.transpose(0,2,1)@V;drho=oldD[:,0,:]+np.einsum('pkd,k->pd',trigD,u)
            cell=(np.floor((z%1)*self.shape).astype(int)@np.array([self.shape[1],1]))
            for k,sg in ((0,-1),(1,1)):
                e=sg*(ev[:,k]-1);ii=selected(e,cell,8) if fixed is None else fixed[pk][k]
                active.append(ii);w=V[ii,:,k]
                tang=np.einsum('pij,pj->pi',J[ii],w)@self.base
                dlog=B[ii,:,None]*drho[ii,None,:]+2*rho[ii,None,None]*(Bx[ii]*w[:,0,None]+By[ii]*w[:,1,None])[:,:,None]*tang[:,None,:]
                force=(-sg*ev[ii,k])[:,None,None]*dlog
                mat=np.zeros((len(ii),self.n))
                for idx,ww in ((j,1-v),(j+1,v)):
                    if idx and ww:mat[:,self.ctrl.starts[idx]:self.ctrl.starts[idx+1]]=ww*self.ctrl.place(idx,force)
                mat[:,self.ctrl.nm:self.ctrl.nm+self.nc]=force.reshape(len(ii),-1)
                mat[:,-len(u):]=(-sg*ev[ii,k])[:,None]*(trig[ii]-mu)
                rows.append(mat);values.extend(e[ii])
            ids.append(active)
        summary=np.array(allv)
        if not grad:return summary
        return summary,np.vstack(rows),np.array(values),ids

def error(z):return max(1-z[:,1].min(),z[:,2].max()-1)

def main():
    ctx.prec=128;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);f=Dens(p)
    train=f.collect(np.unique(np.r_[np.linspace(0,1,21),(np.arange(13)+.641)/13]),(35,43),.313)
    hold=f.collect(np.unique(np.r_[0,1,(np.arange(34)+.417)/34]),(47,53),.689)
    # Use both for the exchange without requiring a lower independent peak
    # to decrease separately. A third independent bank is evaluated last.
    solver=train+hold;x=np.zeros(f.n)
    one=[train[len(train)//2]];r=f.price(one,x,True)
    direction=np.random.default_rng(9141).normal(size=len(x))*.0017;e=2**-18
    diff=(f.price(one,x+e*direction,True,r[-1])[2]-f.price(one,x-e*direction,True,r[-1])[2])/(2*e)
    fd=float(np.max(abs(diff-r[1]@direction)))
    if fd>4e-6:raise ArithmeticError(('full normalized density derivative',fd))
    hist=[];trust=1.;original=f.price(solver,x)
    for step in range(16):
        tab,rows,ev,_=f.price(solver,x,True);before=error(tab);M=csr_matrix(rows)
        A=hstack((M,-M,-np.ones((len(rows),1))),format='csr')
        ru=2*len(FREQ);limit=trust*np.r_[np.full(f.ctrl.nm,.0028),np.full(f.nc,.003),np.full(ru,.0007)]
        reg=np.r_[np.full(f.ctrl.nm,.009),np.full(f.nc,.005),np.full(ru,.002)]
        ans=linprog(np.r_[reg,reg,1.],A_ub=A,b_ub=-ev,bounds=[(0,q) for q in np.r_[limit,limit]]+[(0,2.)],method='highs')
        if not ans.success:hist.append(dict(step=step,status=ans.message));break
        dx=ans.x[:f.n]-ans.x[f.n:-1];ok=False;attempt=[]
        for h in (1.,.5,.25,.125,.0625,.03125,.015625):
            yy=np.rint((x+h*dx)*2**38)/2**38
            if not f.approved(yy):continue
            ee=error(f.price(solver,yy));attempt.append([h,ee])
            if ee<before-2e-7:x=yy;ok=True;break
        hist.append(dict(step=step,accepted=bool(ok),before=before,trials=attempt))
        if not ok:trust*=.48
        if trust<.018:break
    fields,c,u=f.components(x);lip=exact_lip(c,f.ctrl,x[:f.ctrl.nm])
    accepted,K,positive,lap=signed_bound(u,f.base,f.f.log,f.f.cert,f.f.reference_binary_area)
    if not accepted:raise ArithmeticError('entire normalized intrinsic target')
    del train,hold,solver
    ts=np.unique(np.r_[0,1,(np.arange(57)+.661)/57]);full=f.collect(ts,(61,73),.877)
    out=f.price(full,x);start=f.price(full,x*0)
    np.savez_compressed(o/'all_time_anchored_material_and_curvature_controlled_common_density_on_the_exact_area_torus.npz',
       unknown=x,knots=f.ctrl.tem,shape=np.array(f.shape),common=c,material=fields,frequency=FREQ,
       log_density_increment=u,registered_spectrum=out,parent=start,independent_raw_areas=np.array([q[3] for q in full]),
       anchors=f.f.w.at['anchors'],pivots=f.ctrl.piv,terminal_free=f.ctrl.free)
    res=dict(variables=f.n,fd=fd,working_start=error(original),initial_independent=error(start),end_independent=error(out),
       final_spectrum=[out[:,1].min(),out[:,2].max()],independent_times=len(ts),independent_spatial_sites=len(full[0][1]),
       exact_global_material_derivative=str(lip),exact_binary_area_K_upper=K,exact_binary_area_positive_gauss_lower=positive,
       exact_binary_area_laplacian_bound=lap,common_binary_area=f.f.reference_binary_area,history=hist,
       relative_spectrum_scale='the common A0 cancels exactly when both world and comparison have that area',
       geometry='physical normalized surface is unchanged; both endpoint labels are fixed analytically')
    report(o,'complete_positive_curvature_controlled_target_and_registered_map_on_the_exact_area_torus.json',res)
    print('positive curvature-controlled registered metric on the exact area torus',res,flush=True)
if __name__=='__main__':main()
