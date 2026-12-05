"""Use the angular unit tangent and its derivative on both complete sides of the moving material cylinder."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

import r939_fit_the_actual_free_cartesian_annulus_to_the_tapered_full_shoulder_and_spinning_cap_by_a_covariant_second_derivative_projection as spatial
import r939_transport_the_entire_true_spindle_by_a_nonzero_quaternion_blend_of_both_actual_rim_frames_and_correct_its_cartesian_boundary_jets as transfer

v=spatial.velocity
graph=transfer.graph
spec=spatial.spec
dot=lambda a,b:np.sum(a*b,axis=-1)
sc=lambda a:a[...,None]


def differential(field,columns=False):
    w=field.reshape(6,-1,3);T,U,A=w[1],w[2],w[5]
    speed=np.linalg.norm(U,axis=1);mag=np.linalg.norm(T,axis=1)
    if min(speed.min(),mag.min())<1.e-9:raise ArithmeticError('collapsed coordinate direction')
    e=U/sc(speed);ea=dot(e,A);a=dot(T,e);N=A-sc(ea)*e;eu=N/sc(speed)
    q=dot(T,eu);norm=np.linalg.norm(eu,axis=1)
    vals=np.stack((speed,a,mag,q),axis=1)
    if not columns:return vals
    # Each tuple gives the covectors multiplying delta X_x, delta X_u and
    # delta X_uu. The fourth row differentiates T dot partial_u e directly.
    zero=np.zeros_like(T);Tperp=T-sc(a)*e
    je=-(sc(ea)*Tperp+sc(a)*N)/sc(speed**2)-sc(q/speed)*e
    coeff=[(zero,e,zero),(e,Tperp/sc(speed),zero),(T/sc(mag),zero,zero),
           (eu,je,Tperp/sc(speed))]
    return vals,coeff,norm


def physical_basis(blocks,co):
    return sparse.hstack([v.left(co[0][:,j],blocks[1])+v.left(co[1][:,j],blocks[2])+v.left(co[2][:,j],blocks[5])
                          for j in range(3)],format='csr')


class Equations:
    def __init__(self,x,u,W,B,selection):
        self.layout=spatial.Layout(x,u,W,B,selection)
        L=self.layout;sel=L.sel;self.raw=W.reshape(6,-1,3)[:,sel]
        f,_,k=differential(self.raw,True);self.target=f
        self.scale=np.stack((1/f[:,0],1/f[:,2],1/f[:,2],1/(f[:,2]*(.25+k))),axis=1)
        self.weight=L.width

    def rows(self,Y,smooth):
        L=self.layout;X=Y.reshape(6,-1,3)[:,L.sel]
        f,co,k=differential(X,True);e=self.scale*(f-self.target)
        M=[];res=[]
        for i,weight in enumerate((1.,1.,1.,smooth)):
            top=np.maximum(.04,np.quantile(abs(e[:,i]),.88))
            w=self.weight*weight*np.sqrt(1+np.minimum(8.,abs(e[:,i])/top))
            M.append(v.left(w*self.scale[:,i],physical_basis(L.base,co[i])))
            res.append(-w*e[:,i])
        return sparse.vstack(M,format='csr'),np.concatenate(res)

    def audit(self,Y):
        L=self.layout;X=Y.reshape(6,-1,3)[:,L.sel];f,co,k=differential(X,True)
        n=3*L.base[0].shape[1];ray=np.random.default_rng(78564).normal(size=n)*.0003
        P=v.surface(L.B,ray,L.shape).reshape(6,-1,3)[:,L.sel];h=2.e-5
        exact=(differential(X+h*P)-differential(X-h*P))/(2*h)
        predicted=np.stack([physical_basis(L.base,t)@ray for t in co],axis=1)
        return np.max(abs(exact-predicted)/(1+abs(predicted)),axis=0).tolist()

    def measure(self,Y):
        L=self.layout;S=L.measure(Y);X=Y.reshape(6,-1,3)[:,L.sel];f,_,k=differential(X,True)
        E=self.target[:,2]**2-self.target[:,1]**2
        S['angular_evolution_defect']=np.max(abs(self.scale*(f-self.target)),axis=0).tolist()
        S['square_root_margin_min']=float(np.min(k*k*E-self.target[:,3]**2))
        return S


def score(stats):
    return spatial.score(stats)+.35*np.log1p(max(x['angular_evolution_defect'][3] for x in stats))


def solve_field(layout,world,weights):
    mats=[];rhs=[]
    for b,s in zip(layout,world):
        M,r=b.rows(s,weights[0]);mats.append(M);rhs.append(r)
        for (A,d),k in ((b.layout.curvature_rows(s),weights[1]),(b.layout.ordered_rows(s),weights[2])):
            if A is not None:mats.append(k*A);rhs.append(k*d)
    A=sparse.vstack(mats,format='csc');f=np.concatenate(rhs)
    d=A.power(2).sum(axis=0).A1
    N=(A.T@A+sparse.diags(.00005*d+.0001,format='csc')).tocsc()
    return splu(N).solve(A.T@f)



def ambient(W):
    z=W[0,...,2];lo=.27;hi=.69;span=hi-lo;s=(2*z-lo-hi)/span
    active=abs(s)<1;u=np.clip(s,-1.,1.)
    B=(1-u*u)**3;d=-12*u*(1-u*u)**2/span
    dd=-24*(1-u*u)*(1-5*u*u)/span**2
    d=np.where(active,d,0.);dd=np.where(active,dd,0.)
    f=np.stack((B,d*W[1,...,2],d*W[2,...,2],d*W[3,...,2]+dd*W[1,...,2]**2,
                d*W[4,...,2]+dd*W[1,...,2]*W[2,...,2],d*W[5,...,2]+dd*W[2,...,2]**2))
    return f


def joint(a,Ls,movie,out,save):
    A=[ambient(z[2]) for z in Ls];c=np.zeros(3);maxc=.00004;history=[]
    originals=[w[2] for w in Ls];ref=originals
    for j in range(3):
        reduced=1.e-7*np.eye(3);rhs=np.zeros(3);answers=[]
        for fields in movie:
            cols=[];mats=[];ys=[]
            for ix in (0,1):
                k=Ls[ix];x,u,W,B,kernel=k;L=kernel.layout;Y=fields[ix]
                Xref=ref[ix].reshape(6,-1,3)[:,L.sel];V=A[ix].reshape(6,-1)[:,L.sel]
                f0,co0,cur=differential(Xref,True);kv=Equations(x,u,ref[ix],B,np.unravel_index(L.sel,(len(x),len(u))))
                X=Y.reshape(6,-1,3)[:,L.sel];fv,co,tcur=differential(X,True)
                errors=(fv-f0)*kv.scale
                for m,weight in enumerate((1.,1.,1.,.56)):
                    err=errors[:,m];ww=L.width*weight*np.sqrt(1+np.minimum(8.,abs(err)/max(.04,np.quantile(abs(err),.88))))
                    fac=ww*kv.scale[:,m]
                    mats.append(v.left(fac,physical_basis(L.base,co[m])))
                    cols.append(sc(fac)*(sc(V[1])*co0[m][0]+sc(V[2])*co0[m][1]+sc(V[5])*co0[m][2]))
                    ys.append(-ww*err)
                for (M,d),w in ((L.curvature_rows(Y),.12),(L.ordered_rows(Y),18.)):
                    if M is not None:
                        mats.append(w*M);cols.append(np.zeros((M.shape[0],3)));ys.append(w*d)
            M=sparse.vstack(mats,format='csc');C=np.concatenate(cols);r=np.concatenate(ys)
            D=M.T@C;d=M.power(2).sum(axis=0).A1
            Z=splu((M.T@M+sparse.diags(.00005*d+.0001,format='csc')).tocsc()).solve(np.column_stack((M.T@r,D)))
            reduced+=C.T@C-D.T@Z[:,1:];rhs+=D.T@Z[:,0]-C.T@r;answers.append(Z)
        from scipy.optimize import minimize
        red=(reduced+reduced.T)/2
        def objective(y):
            v=maxc*y-c
            return float(.5*v@red@v-rhs@v),maxc*(red@v-rhs)
        opt=minimize(objective,c/maxc,jac=True,method='SLSQP',constraints=[dict(type='ineq',fun=lambda y:1-y@y,jac=lambda y:-2*y)],
                     options=dict(ftol=1.e-14,maxiter=100))
        newc=maxc*opt.x/max(1.,float(np.linalg.norm(opt.x)));dc=newc-c
        DY=[]
        for Z in answers:
            coef=Z[:,0]+Z[:,1:]@dc
            DY.append([v.surface(k[3],coef,k[2].shape) for k in Ls])
        def merit(shift,models):
            stats=[]
            for i in (0,1):
                x,u,W,B,k=Ls[i];sel=k.layout.sel;G=W+sc(A[i])*shift
                ker=Equations(x,u,G,B,np.unravel_index(sel,(len(x),len(u))))
                stats.extend(ker.measure(o[i]) for o in models)
            return score(stats)
        before=merit(c,movie);best=None;tries=[]
        for step in (1.,.55,.24,.095,.035):
            nr=c+step*dc
            states=[[a0+step*dy for a0,dy in zip(old,row)] for old,row in zip(movie,DY)]
            try:value=merit(nr,states)
            except (ArithmeticError,np.linalg.LinAlgError):value=np.inf
            tries.append([step,float(value) if np.isfinite(value) else None])
            if value<before-1.e-7 and (best is None or value<best[0]):best=value,step,nr,states
        history.append(dict(before=before,amplitude_costs=tries,proposed_reference_vector=newc.tolist()))
        if best is None:break
        val,step,c,movie=best
        history[-1].update(selected=step,shared_reference=c.tolist(),score=val)
        ref=[w+sc(f)*c for w,f in zip(originals,A)]
    # True central compact initial deformation. Its reflected lower half has
    # the same displacement norm. All derivative bounds hold in all space.
    alpha=12/np.sqrt(5)*(4/5)**2*np.linalg.norm(c)/.42;beta=24*np.linalg.norm(c)/.42**2
    R=.297887;diam=2.962800
    record=dict(history=history,reference_vector=c.tolist(),first_derivative=float(alpha),second_derivative=float(beta),
                transferred_reach=float((1-alpha)**2*R/(1+alpha+R*beta)),diameter_upper=float((1+alpha)*diam),fields=[])
    for i,(x,u,_,B,k) in enumerate(Ls):
        entry=dict(reference_file=spec.save_npz(a.out/f'actual-shared-physical-reference-{i}.npz',x=x,u=u,W=ref[i]),times=[])
        for j,(o,row) in enumerate(zip(movie,out['stages'])):
            stats=graph.full(o[i],ref[i],x,u)
            stats['file']=spec.save_npz(a.out/f'actual-shared-cauchy-{row["t"]}-{i}.npz',x=x,u=u,W=o[i]);entry['times'].append(stats)
        record['fields'].append(entry)
    out['joint_actual_initial_shape']=record;save()


def main(a,c):
    cfg=c['resolve'];start=time.perf_counter();Ls=[]
    for i in range(3):
        if i<2:
            with np.load(a.input/'saved_reference'/f'clean-reference-{i}.npz') as z:x,u,W=z['x'],z['u'],spec.warp(z['W'])
        else:
            with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as z:x,u,W=z['x'],z['u'],z['W']
        B=v.basis(x,u,*cfg['basis'])
        # Both fitting layouts use interior radial stations. Every fourth
        # angular index in the third grid is held back for reporting.
        sx,du=((1,2),(2,3),(2,4))[i]
        take=np.ix_(np.flatnonzero((x>0)&(x<1))[::sx],np.arange(i%du,len(u),du))
        Ls.append((x,u,W,B,Equations(x,u,W,B,take)))
    out=dict(status='in progress',stages=[]);movie=[]
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for t in cfg['times']:
        orig=[]
        for i,(_,_,W,B,L) in enumerate(Ls):
            p=cfg['fields'][str(t)][i]
            with np.load(a.input/'quat_parent'/p) as z:
                assert np.array_equal(z['x'],Ls[i][0]) and np.array_equal(z['u'],Ls[i][1]);orig.append(z['W'])
        # The first stage uses two of the three layouts. The full third grid
        # supplies no objective rows and enters only post-fit tests.
        fit=[k[4] for k in Ls[:2]];y=list(orig);coef=np.zeros(3*Ls[0][3][0].shape[1]);trace=[]
        check=fit[0].audit(y[0]);baseline=[graph.full(f,k[2],k[0],k[1]) for f,k in zip(y,Ls)]
        if max(check)>.00003:raise ArithmeticError(('actual spatial differential',check))
        stats=[b.measure(p) for b,p in zip(fit,y)];value=score(stats)
        for j in range(cfg['steps']):
            tried=[];best=None
            for weights in cfg['weights']:
                sol=solve_field(fit,y[:2],weights)
                dy=[v.surface(k[3],sol,k[2].shape) for k in Ls]
                for amp in (1.,.52,.24,.1,.04):
                    candidate=[f+amp*z for f,z in zip(y,dy)]
                    try:
                        observed=[l.measure(p) for l,p in zip(fit,candidate)];rank=score(observed)
                    except (ArithmeticError,np.linalg.LinAlgError):rank=np.inf
                    tried.append([weights,amp,rank if np.isfinite(rank) else None])
                    if rank<value-1.e-7 and (best is None or rank<best[0]):best=rank,candidate,amp*sol,observed,amp,weights
                if best is not None:break
            if best is None:
                trace.append(dict(rejected=tried));break
            value,y,step,stats,amp,weights=best;coef+=step;trace.append(dict(score=float(value),amp=float(amp),weights=weights,attempts=tried))
        rec=dict(t=t,differential_fd=check,before=baseline,trace=trace,fields=[],coefficient=spec.save_npz(a.out/f'polar-position-cauchy-{t}.npz',coefficient=coef))
        for i,(x,u,W,B,L) in enumerate(Ls):
            stats=graph.full(y[i],W,x,u);stats['evolution']=L.measure(y[i]);stats['file']=spec.save_npz(a.out/f'actual-two-ended-position-{t}-{i}.npz',x=x,u=u,W=y[i]);rec['fields'].append(stats)
        out['stages'].append(rec);movie.append(y);save()
    joint(a,Ls,movie,out,save)
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('input','out','config'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
