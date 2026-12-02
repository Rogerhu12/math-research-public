"""Reduce a fresh affine nodal predictor's true nonlinear residual with the full slope jet fixed to first order."""
import argparse
from fractions import Fraction
import math
import json
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
from guarded_secant_mixture import contract,sha
from fresh_joint_return import center
from spectral_trace_step import samples,collar
from rim_trace_objective import RimObjective
from annulus_lobatto import Annulus,Q,assemble,fl,physical
from radial977_joint_return import actual_shape
from annulus_angular_spectrum import sample
from affine_macro_model import install_background

def interp(mesh,y,v,idx):
    n=len(mesh)-1
    idx=np.asarray(idx)
    j=np.where(idx==4*n,n-1,idx%n)
    t=np.where(idx==4*n,1.,(idx//n)/4.)
    h=mesh[j+1]-mesh[j];shape=(len(j),)+(1,)*(y.ndim-1)
    T=t.reshape(shape);H=h.reshape(shape)
    Y=(1-3*T**2+2*T**3)*y[j]+(3*T**2-2*T**3)*y[j+1]+H*((T-2*T**2+T**3)*v[j]+(-T**2+T**3)*v[j+1])
    V=(6*T-6*T**2)*(y[j+1]-y[j])/H+(1-4*T+3*T**2)*v[j]+(-2*T+3*T**2)*v[j+1]
    return mesh[j]+t*h,Y,V

def hot(data,n):
    result=set()
    for k in (0,1):
        pos=[]
        for i in np.argsort(data[:,k])[::-1]:
            j=i%n+i//n*.25 if i!=4*n else n
            if min((abs(j-q) for q in pos),default=1e9)>2:
                result.add(int(i));pos.append(j)
                if len(pos)==5:break
    return result

def exact_slope_change(packet,old,new):
    # Interpret every separately archived binary64 input as an exact rational.
    # This also accounts for the rounding of the emitted physical target.
    F=Fraction
    d=[F(b)-F(a) for a,b in zip(old,new,strict=True)]
    with np.load(packet) as z:
        m=len(z['physical_H']);hi=z['actual_shoulder_jacobian'];lo=z['Jphysical'];mc=z['columns']
        residue=[]
        for j in (2*m,*range(m)):
            A=[-F(v) for v in mc[j]] + [F(a)-F(b) for a,b in zip(hi[j],lo[j],strict=True)]
            residue.append(sum(a*delta for a,delta in zip(A,d,strict=True)))
    upper=lambda q:math.nextafter(float(q),math.inf)
    return dict(max_coefficient=upper(max(map(abs,residue))),
                full_slope_circle=upper(sum(map(abs,residue))),
                full_mixed_circle=upper(sum(2*i*abs(q) for i,q in enumerate(residue))))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('center','target','certificate','design','source-design','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--growth',type=float,default=.45);p.add_argument('--floor',type=float,default=.2990)
    p.add_argument('--g-margin',type=float,default=2e-9)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    old,receipt,cut,sh=center(a.center,a.target)
    read=lambda p:json.loads(p.read_bytes())
    spec=read(a.target);info=read(a.design);cert=read(a.certificate)
    assert cert['source_field']==receipt['field'] and cert['source_columns']==receipt['guard_and_column_packet']
    assert info['target_sha256']==sha(a.target) and sha(a.source_design)==info['source_full_design']
    old_design=read(a.source_design); minimum_S=old_design['minimum_sampled_S_guard']
    with np.load(old.field) as z:
        x=z['x'];y=z['y'].T;v=z['dy'].T;H=z['Hphysical'];C=z['coefficients']
    with np.load(cut) as z:U,P,J=z['U'],z['P'],z['J']
    m=len(H); n=len(x)-1; base=np.r_[C,H]
    end=np.array([float.fromhex(s) for s in spec['coefficients_hex']+spec['target_height_hex']])
    prior=end-base
    sc=np.array([float.fromhex(s) for s in cert['control_scales_hex']])
    budget=info['chosen']['independent_original_budget'];rim_work_budget=budget*(1-1e-4)
    with np.load(old.columns/'macro-columns.npz') as z:
        rim=RimObjective(z,True,independent_budget=budget)
        g=np.r_[np.zeros(13),z['support_gap_height_jacobian']]
        collars=collar(json.loads(z['windows'].item()))
    A=rim.shoulder['dp']-rim.annulus['dp'];scaled=A*sc
    N=null_space(scaled/np.max(abs(scaled),axis=1)[:,None],rcond=2e-13)
    assert N.shape==(45,12)
    basis=sc[:,None]*N; d=N.shape[1];zero=np.zeros(d)
    tangent=old.columns/'all-node-tangents.npz';assert sha(tangent)==receipt['nodal_tangent_file']
    directions=np.c_[prior,basis]
    Y=contract(tangent,'y_tangent',directions);V=contract(tangent,'dy_tangent',directions)
    yy=y+Y[:,:,0];vv=v+V[:,:,0];dY=Y[:,:,1:];dV=V[:,:,1:]
    geo=read(old.geometry);fl.RO=Q(1,100000)
    bg=fl.numerical([(Q(l),Q(h),list(map(Q,cc))) for l,h,cc in geo['log_bernstein']])
    md=Annulus(bg,H.copy(),np.zeros(m),264);raw=md.background;md.U0,md.P0,md.J0=U,P,J
    def change(final):
        md.H=final[13:].copy();md.background=raw;install_background(md,final[:13])
    def full(u,original=False):
        delta=prior+basis@u if not original else np.zeros_like(prior)
        final=base+delta;change(final)
        if original:yt,vt=y,v
        else:
            yt=yy+dY@u;vt=vv+dV@u
            correction=final-base-delta
            if np.any(correction):
                yt+=contract(tangent,'y_tangent',correction[:,None])[:,:,0];vt+=contract(tangent,'dy_tangent',correction[:,None])[:,:,0]
        F,D=assemble(md,x,np.c_[yt,vt],1.)
        rows=[]
        for xt,Yt,Vt in samples(x,yt,vt):
            for j in range(0,len(xt),32):
                z=sample(md,xt[j:j+32],Yt[j:j+32],Vt[j:j+32],m,264)
                rows.append(np.c_[z['root_mean_square_high'],z['high8_radial_hessian']])
        score=np.vstack(rows)
        shape_model=Annulus(bg,final[13:].copy(),np.zeros(m),528);install_background(shape_model,final[:13])
        return score,dict(projected=float(np.max(abs(F))),l2=float(np.linalg.norm(F)),domain=float(D),
                          row=int(np.argmax(abs(F))),spectral=score.max(axis=0).tolist(),shape=actual_shape(shape_model,x,yt,vt))
    baseS,origin=full(zero,True);maxS=baseS.max(axis=0)
    eS,eRecord=full(zero);F0=eRecord['projected'];assert abs(F0-.007886553656838616)<1e-11
    full_hot=hot(baseS,n)|hot(eS,n);radius=list(sorted(set(range(0,n,9))|set(range(655,780,3))|{715,716}))
    idx=radius+[2*n+k for k in radius]+[4*n]
    at,by,bv=interp(x,yy,vv,idx);_,ty,tv=interp(x,dY,dV,idx)
    def metrics(step):
        rg=rim.probe(step);floor=float(receipt['actual_G']+g@step)
        ratio=min(float(np.min((np.asarray(w,float)+np.asarray(Ac,float)@(C+step[:13]))/np.asarray(w,float))) for _,_,w,Ac in collars)
        return rg,floor,ratio
    def responses(circles):
        atS,yS,vS=interp(x,yy,vv,sorted(circles));_,dyS,dvS=interp(x,dY,dV,sorted(circles))
        def evaluate(u):
            change(base+(prior+basis@u));eq,_=physical(md,at,by+ty@u,bv+tv@u)
            s=sample(md,atS,yS+dyS@u,vS+dvS@u,m,264)
            return (eq/F0).ravel(),(np.c_[s['root_mean_square_high'],s['high8_radial_hessian']]/maxS).ravel()
        return evaluate
    u=zero.copy();trust=.12;best=F0;hist=[]
    for it in range(16):
        evaluate=responses(full_hot);r,s=evaluate(u);top=max(abs(r))
        jac=[];hs=[]
        for j in range(d):
            e=zero.copy();e[j]=1e-5
            minus,lo=evaluate(u-e);plus,hi=evaluate(u+e)
            jac.append((plus-minus)/(2*e[j]));hs.append((hi-lo)/(2*e[j]))
        R=np.array(jac).T;G=np.array(hs).T
        active=(abs(r)>.12*top)|(np.linalg.norm(R,axis=1)*trust>.08*top)
        M=[np.c_[R[active],-np.ones(active.sum())],np.c_[-R[active],-np.ones(active.sum())],np.c_[G,np.zeros(len(G))]]
        rhs=[-r[active],r[active],1-1.1e-5-s]
        def bound(L,b):
            M.append(np.c_[L,np.zeros(len(L))]);rhs.append(np.atleast_1d(b))
        step=prior+basis@u;q=step/sc
        bound(N,a.growth-q);bound(-N,a.growth+q)
        side=rim.shoulder
        for sign in (-1.,1.):
            bound((sign*rim.jac/rim_work_budget-side['dc'])@basis,
                  side['c']+side['dc']@step-sign*(rim.error+rim.jac@step)/rim_work_budget)
        bound((-g@basis)[None,:]*1e4,(receipt['actual_G']+g@step-a.floor-a.g_margin)*1e4)
        for _,_,w,Ac in collars:
            w=np.asarray(w,float);Ac=np.asarray(Ac,float)
            bound(-Ac@basis[:13]/w[:,None],.8+Ac@(C+step[:13])/w)
        fit=linprog(np.r_[zero,1.],A_ub=np.vstack(M),b_ub=np.concatenate(rhs),
                    bounds=[(-trust,trust)]*d+[(0,None)],method='highs',
                    options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        if not fit.success:print('LP fail',it,fit.message,flush=True);break
        print('restricted',it,'trust',trust,'predicted',float(fit.x[-1]),flush=True)
        took=False
        for alpha in (1.,.5,.25,.125,.0625):
            cand=u+alpha*fit.x[:-1];rr,spec0=evaluate(cand)
            final=base+(prior+basis@cand);step=final-base;rg,cg,cl=metrics(step)
            if max(abs(rr))>=top-.00005 or max(spec0)>1-1e-5 or rg['linear_trace_independent']>=budget or cg<a.floor or cl<.2-1e-12:continue
            fS,row=full(cand);sr=np.array(row['spectral'])/maxS
            trial=dict(iteration=it,alpha=alpha,reduced_projected=float(max(abs(rr))),spec_ratio=sr.tolist(),
                       independent=rg,G=cg,collar=cl,normalized_control=float(np.max(abs(step/sc))),
                       max_difference_33=float(np.max(abs(A@(step-prior)))),**row)
            hist.append(trial);print(it,alpha,row['projected'],sr.tolist(),cg,flush=True)
            full_hot|=hot(fS,n)
            if max(sr)>1-1e-5 or row['shape']['minD']<=0 or row['shape']['minS']<minimum_S or row['shape']['maxK']>3.335 or row['projected']>=best*(1-1e-5):continue
            u=cand;best=row['projected'];took=True
            outtarget={**spec,'coefficients_hex':[float(t).hex() for t in final[:13]],'target_height_hex':[float(t).hex() for t in final[13:]]}
            f=a.out/'target.json';f.write_text(json.dumps(outtarget,indent=2)+'\n')
            report=dict(target_sha256=sha(f),chosen=trial,relative_remainder=best/F0,base=origin,old=eRecord,
                nullspace_coordinate=u.tolist(),source=sha(a.target),center=receipt['field'],parent_columns=receipt['guard_and_column_packet'],
                source_tangents=receipt['nodal_tangent_file'],source_scale_certificate=sha(a.certificate),source_design=sha(a.design),
                rounded_input_slope_preservation=exact_slope_change(old.columns/'macro-columns.npz',end,final),
                growth=a.growth,Gfloor=a.floor,design_G_interior=a.g_margin,design_rim_work_budget=rim_work_budget,required_spectral_ratio=1-1e-5,minimum_sampled_S_guard=minimum_S,slope_ratio={nm:float(np.max(abs(bv+J@step))/np.max(abs(bv))) for nm,bv,J in rim.groups},
                trials=hist,scope='Original nonlinear residual, 3905 direct spectra and sampled shape evaluated on an affine predictor. Nonlinear field recorrection and physical shoulder remain distinct obligations.')
            (a.out/'design.json').write_text(json.dumps(report,indent=2)+'\n')
            break
        if not took:trust*=.5
        if trust<.001:break
    (a.out/'attempts.json').write_text(json.dumps(dict(source=sha(a.target),design_source=sha(Path(__file__)),
        parent_center=receipt['field'],initial=F0,best=best,trials=hist),indent=2)+'\n')

if __name__=='__main__':main()
