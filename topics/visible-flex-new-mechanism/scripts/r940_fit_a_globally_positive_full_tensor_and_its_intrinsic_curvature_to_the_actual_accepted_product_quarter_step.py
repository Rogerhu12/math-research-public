"""Choose one globally positive three-component torus reference for the physical quarter-step."""
from pathlib import Path
import hashlib,json
import numpy as np
from flint import arb,ctx
from scipy.linalg import eigh
from scipy.optimize import linprog
from affine_conformal_rows import Basis,points,SH
from spatially_weighted_true_section_reference import period_table,packed
from embedded_affine_candidate import eigs
from actual_joint_fixed_product_torus_world import movie_bank
from fixed_spatial_torus_full_Gram_Gauss_Newton import Frozen,digest
from selected_embedded_reference import load_world
from registered_torus_changed_physical_proof import accepted
from actual_integrable_successor_validator import load_actual
from large_periodic_world_loads import Projector
from real_quadratic_world_trial import sample_H
from free_additive_intrinsic_torus_target import AdditiveTarget,spatial_product_jets,quadratic,differential_quad,components,symmetric
from constant_area_parallel_repair import report

SIZE=(7,9);M=np.prod(SIZE);NV=3*M+1;DEN=2**35
ELEMENT=symmetric(np.eye(3))

def quantize(v):
    r=np.rint(v*DEN).astype(np.int64)
    if not -1e-6<=v[-1]<=.25+1e-6:raise ArithmeticError('positive retained base')
    r[-1]=max(0,min(DEN//4,r[-1]))
    P=r[:-1].reshape(M,3)
    if np.min(P[:,[0,2]]-abs(P[:,1,None]))<-2e-6*DEN:raise ArithmeticError('LP left the positive control cone')
    P[:,0]=np.maximum(P[:,0],abs(P[:,1]));P[:,2]=np.maximum(P[:,2],abs(P[:,1]))
    return r/DEN

class Field:
    def __init__(self,ref,q,frames):
        entries=[]
        for x in np.array_split(q,(len(q)+499)//500):
            T=ref.model(x);entries.append(spatial_product_jets(T,ref.w,ref.s))
        self.g,self.dg,self.k=map(np.concatenate,zip(*entries))
        self.F=AdditiveTarget(q,SIZE,frames)
        self.hold=np.linalg.det(self.g)*self.k-quadratic(self.g,self.dg)
        self.C=frames[:,None]@ELEMENT@frames[:,None].swapaxes(-1,-2)
    def state(self,v):
        b,bx,by,bxx,bxy,byy=self.F.values(v[:-1]);keep=1-v[-1]
        h=keep*self.g+b;e=keep*self.dg+np.stack((bx,by),axis=1)
        D=np.linalg.det(h)
        if np.min(D)<=0 or np.min(h[:,0,0])<=0:raise ArithmeticError('lost SPD')
        k=(keep*self.hold+bxy[:,0,1]-.5*(byy[:,0,0]+bxx[:,1,1])+quadratic(h,e))/D
        return h,e,k
    def row(self,S,ix,d=0):
        a=self.F.B[d][ix].toarray()[:,:,None]*np.einsum('pij,ncij->pnc',S,self.C)
        return a.reshape(len(ix),3*M)
    def g_rows(self,S,ix):
        return np.column_stack((self.row(S,ix),-np.einsum('pij,pij->p',S,self.g[ix])))
    def scale_grad(self,h):
        rho=np.sqrt(np.linalg.det(h));mu=rho/rho.sum()
        return (-.5*mu)@self.g_rows(np.linalg.inv(h),np.arange(len(h)))
    def k_rows(self,h,e,rawk,ix,scale,ds):
        hi=h[ix];ei=e[ix];k=rawk[ix];D=np.linalg.det(hi);U=np.linalg.inv(hi)
        zero=hi*0;d0=ei*0;L=[]
        for order in range(6):
            charges=[]
            for el in ELEMENT:
                z=np.broadcast_to(el,hi.shape)
                if order==0:w=differential_quad(hi,ei,z,d0)-D*k*np.einsum('pij,pij->p',U,z)
                elif order in (1,2):
                    dde=d0.copy();dde[:,order-1]=z;w=differential_quad(hi,ei,zero,dde)
                else:w=np.full(len(D),[-.5*el[1,1],el[0,1],-.5*el[0,0]][order-3])
                charges.append(w/D)
            v=np.stack(charges,axis=1);v[:,1]*=.5;L.append(self.row(symmetric(v),ix,order))
        dv=(-self.hold[ix]+differential_quad(hi,ei,-self.g[ix],-self.dg[ix]))/D+k*np.einsum('pij,pij->p',U,self.g[ix])
        return (np.column_stack((sum(L),dv))-k[:,None]*ds)/scale
    def h_rows(self,ph,shape):
        n=int(np.prod(shape));ix=np.arange(n);U=ph.inverse.reshape(n,2,2);dm=ph.D.reshape(n,2,2);rho=ph.density.ravel();B=U@dm;R=[]
        for a,b in ((0,0),(0,1),(1,1)):
            A=.5*np.sum(dm[:,:,a]*B[:,:,b],axis=1)[:,None,None]*U-B[:,:,a,None]*B[:,None,:,b]
            R.append((rho/n)@self.g_rows(A,ix))
        return np.stack(R)

def price(m,a,v,astar,bank,periods,shape,r):
    h,e,k=m.state(v);ha,ea,ka=a.state(v);rho=np.sqrt(np.linalg.det(ha));scale=astar/rho.mean()
    lo,hi=eigs(bank,h*scale);ph=period_table(h[:np.prod(shape)],shape);L=np.linalg.inv(np.linalg.cholesky(ph.H))
    hd=np.max(abs(np.log(np.linalg.eigvalsh(L@periods@L.T))))
    return [float(max(1-lo.min(),hi.max()-1)),float(hd),float(np.max(abs(k/scale))*r*r),float(np.mean(rho*np.maximum(0,ka)))],(h,e,k,ha,scale,ph,lo,hi)

def constraints(m,a,v,vals,record,ht,raw,shape,r,trust):
    h,e,k,ha,scale,ph,lo,hi=record;ds=a.scale_grad(ha);rows=[];rhs=[]
    for side,ev in ((-1,lo),(1,hi)):
        score=side*(ev-1);t=score.argmax(0);ix=np.argsort(-score.max(0))[:270];V=[];coef=[]
        for j in ix:
            lam,C=eigh(raw[t[j],j],scale*h[j]);u=C[:,int(side==1)];V.append(np.outer(u,u));coef.append(-side*lam[int(side==1)])
        z=np.asarray(coef)[:,None]*(scale*m.g_rows(np.array(V),ix)+ds[None])
        rows.extend(np.c_[z,-np.ones(len(z)),np.zeros(len(z))]);rhs.extend(-score[t[ix],ix])
    HJ=m.h_rows(ph,shape)
    for h2 in ht:
        ew,vv=eigh(h2,ph.H)
        for i in range(2):
            sg=np.sign(np.log(ew[i]));rows.append(np.r_[-sg*packed(vv[:,i][None])[0]@HJ,0,-1]);rhs.append(-abs(np.log(ew[i])))
    ix=np.argsort(-abs(k))[:180];DK=m.k_rows(h,e,k,ix,scale,ds)
    # Both signed curvature constraints are recomputed after every actual control update.
    for sg in (-1,1):
        rows.extend(np.c_[sg*r*r*DK,np.zeros((len(ix),2))]);rhs.extend(.77-sg*r*r*k[ix]/scale)
    P=v[:-1].reshape(M,3)
    for j in range(M):
        for diag in (0,2):
            for sg in (-1,1):
                row=np.zeros(NV+2);row[3*j+diag]=-1.;row[3*j+1]=sg;rows.append(row);rhs.append(P[j,diag]-sg*P[j,1])
    bounds=[(-trust,trust)]*(NV-1)+[(max(-trust,-v[-1]),min(trust,.25-v[-1])),(0,vals[0]+1e-6),(0,vals[1]+1e-6)]
    return linprog(np.r_[np.zeros(NV),1,.40],A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')

def audit(m,a,v,astar,periods,shape):
    # Check the exact additive curvature, area normalization, and marked
    # conductivity differential at a nonzero positive spatial control field.
    rng=np.random.default_rng(527);z=v.copy();P=z[:-1].reshape(M,3)
    P[:,0]=rng.uniform(.012,.03,M);P[:,2]=rng.uniform(.012,.03,M);P[:,1]=rng.uniform(-.006,.006,M);z[-1]=.02
    h,e,k=m.state(z);ha,_,_=a.state(z);astar=float(astar)
    sc=astar/np.sqrt(np.linalg.det(ha)).mean();ds=a.scale_grad(ha);ix=np.arange(0,len(k),max(1,len(k)//51))
    d=rng.normal(size=NV);d/=max(abs(d));h0=period_table(h[:np.prod(shape)],shape)
    dk=m.k_rows(h,e,k,ix,sc,ds)@d;dh=m.h_rows(h0,shape)@d
    out=[]
    for sg in (-1,1):
        zz=z+sg*1e-6*d;g,_,kk=m.state(zz);ga,_,_=a.state(zz);s=astar/np.sqrt(np.linalg.det(ga)).mean()
        out.append((kk[ix]/s,components(period_table(g[:np.prod(shape)],shape).H),np.log(s)))
    err=[float(np.max(abs((out[1][0]-out[0][0])/2e-6-dk))/max(1,max(abs(dk)))),
         float(np.max(abs((out[1][1]-out[0][1])/2e-6-dh))),float(abs((out[1][2]-out[0][2])/2e-6-ds@d))]
    if max(err)>4e-5:raise ArithmeticError(('actual additive curvature/period/area audit',err))
    return err

def main():
    ctx.prec=180;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    seed,ts,g,oldt=load_world();old,_,_,_,_=accepted();(half,_,_,_),_,_=load_actual()
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    ref=Frozen(p,seed,old,half,ts,g,prior);pr=Projector()
    root=json.loads((p/'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json').read_text())
    f=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    if root['selected'] is None or root['trials'][root['selected']]['gain']!=.25:raise ArithmeticError('quarter-step identity')
    new=f['material_ticks'];K=pr.world(half,f['selected_ticks']);D=float(arb(root['actual_new_endpoint']['initial_physical_diameter']).upper())
    # The frames become fixed dyadic inputs. Whole-metric positivity subsequently
    # only uses P_j nonnegative and keep>=3/4, independently of frame rounding.
    xy=np.indices(SIZE).reshape(2,-1).T/np.array(SIZE);frames_int=np.rint(np.linalg.cholesky(ref.at(xy))*DEN).astype(np.int64);frames=frames_int/DEN
    make=lambda q:Field(ref,q,frames)
    shape=(29,35);q=np.vstack((points(shape),points((41,47),.612),g['q'][::3]))
    m=make(q);a=make(points((75,83),.451));r=D/10
    times=np.unique(np.r_[ts[::4],ts[[0,1,2,3,24,140,144,192,193,194,227,292,-1]],(np.arange(53)+.389)/53])
    pt=np.unique(np.r_[ts[::7],ts[[0,140,144,192,292,-1]],(np.arange(25)+.32)/25])
    A=Basis(points((105,115),.487),*SH,1);H=sample_H(K,ts,pt,Basis(points(shape),*SH,1),shape)
    bank=movie_bank(K,ts,g,q,A,times,prior,new);v=np.zeros(NV);states=[v.copy()];history=[]
    checks=audit(m,a,v,g['astar'],H,shape)
    print('actual complete additive target curvature, period and area differentials',checks,flush=True)
    for i in range(9):
        val,rec=price(m,a,v,g['astar'],bank,H,shape,r)
        sol=constraints(m,a,v,val,rec,H,bank,shape,r,max(.008,.034*.89**i))
        row=dict(before=val,status=sol.message,trials=[]);history.append(row)
        if not sol.success:break
        best=None
        for gain in (1.,.5,.25,.125,.0625):
            zz=quantize(v+gain*sol.x[:NV]);meas,_=price(m,a,zz,g['astar'],bank,H,shape,r)
            row['trials'].append((gain,meas))
            if meas[0]<val[0]-1e-7 and meas[1]<val[1]+1e-7 and meas[2]<.77 and meas[3]>4*np.pi+.25:
                score=meas[0]+.4*meas[1]
                if best is None or score<best[0]:best=score,zz,gain
        if best is None:break
        _,v,row['gain']=best;states.append(v.copy());print('positive complete tensor step on the actual quarter world',i,row,flush=True)
    del bank,m,a
    wh=(43,49);qw=np.vstack((points(wh),points((55,63),.509),g['q']))
    m=make(qw);a=make(points((113,127),.433))
    ht=np.unique(np.r_[ts,oldt,(np.arange(107)+.451)/107]);hp=np.unique(np.r_[pt,ts[::4],(np.arange(53)+.627)/53])
    H=sample_H(K,ts,hp,Basis(points(wh),*SH,1),wh)
    bank=movie_bank(K,ts,g,qw,A,ht,prior,new);held=[];Hs=[]
    for z in states:
        v0,u=price(m,a,z,g['astar'],bank,H,wh,r);held.append(v0);Hs.append(u[5].H.tolist())
    eligible=[j for j,v0 in enumerate(held) if j and v0[0]<held[0][0] and v0[1]<held[0][1] and v0[2]<.77 and v0[3]>4*np.pi+.25]
    ix=min(eligible,key=lambda j:held[j][0]+.4*held[j][1]) if eligible else 0
    integer=np.rint(states[ix]*DEN).astype(np.int64);P=integer[:-1].reshape(M,3)
    if np.min(P[:,[0,2]]-abs(P[:,1,None]))<0 or not 0<=4*int(integer[-1])<=DEN:raise ArithmeticError('global positive control arithmetic')
    label='full_positive_additive_static_tensor_on_the_accepted_registered_quarter_step'
    np.savez_compressed(out/(label+'.npz'),control=integer,frames=frames_int,denominator=DEN,grid=SIZE,
        fixed_base_sha=ref.sha,world_sha=digest(K),prior_chart_sha=digest(prior),last_chart_sha=digest(new),selected=ix,
        all_controls=np.rint(np.asarray(states)*DEN).astype(np.int64),held=held,periods=Hs,material=qw,time=ht)
    result=dict(world=digest(K),base_target=ref.sha,selected=ix,held=held,held_material=len(qw),held_times=len(ht),
        held_harmonic=Hs[ix],retained_base_fraction=(DEN-int(integer[-1]))/DEN,dyadic_denominator=DEN,
        minimum_positive_control_margin=int(np.min(P[:,[0,2]]-abs(P[:,1,None]))),FD=checks,history=history,
        target_definition='constant area multiple of (1-sigma) times previous actual tensor plus positive cubic B-spline sum of fixed dyadic frame congruences; same over all times')
    report(out,label+'.json',result)
    print('held complete positive three-component target on the new physical quarter',ix,held,result['retained_base_fraction'],checks,flush=True)

if __name__=='__main__':main()
