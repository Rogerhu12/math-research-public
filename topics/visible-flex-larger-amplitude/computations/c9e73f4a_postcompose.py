"""Joint target-cylinder registration and physical refinement of the certified 0280 object."""
import argparse,hashlib,json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy import sparse
import osqp
from c9e73f4a_native_cartesian import restored,Frame,world,ORDER
from c9e73f4a_axial_cartesian import BANDS_ALL,M,Bank,fg,JointFixed,StreamFrame,mesh,projector,original_grid,state_geometry
from c9e73f4a_target_shears import TargetShears,eigen_rows,symmetric_error
MAP='36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4'
AXES='8b3392ada77bbd309ac270aa874a21efb2e6cbfa4e01d9d8b62a540aa7d5f09e'
XYZ='0280b060a24e08457ed1b9dcb129e7791fa39b459c2550345577cced77e84c0a'
PHYSICAL='cd517016b12b48997ade7f3e7f61c99afb2f023669c59b82f5ce536b509a43a3'
SHOULDER='58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686'
CAP='49b7f20feb2d6590a7084072ea05f770ce52e5bab3240f3195099c52e906dbb9'
FIXED=dict(shoulder_sha256=SHOULDER,positive_developed_cap_profile_sha256=CAP,cap_metric='dy^2+dz^2+dB^2 on the positive material disk; dy^2+dz^2 on the negative disk')
def key(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def profiles(f,v,derivative=False):
    ch=f.ch
    if derivative:
        r,rv,a,av,*_=ch.reference(v,ch.fixed_radius,f.c,False)
        return a,r,av,rv
    p=f.ref(np.clip(v,ch.R.t[0],1.))*(v>=ch.R.t[0])[:,None]
    w=fg.cut(v,ch.flat,.91)[0];r=w*ch.fixed_radius+(1-w)*(ch.rho+ch.L*(1-v))+p[:,0];a=ch.L+p[:,1]
    w=fg.cut(v,ch.hard,ch.transition)[0]
    return w*ch.L+(1-w)*a,w*ch.fixed_radius+(1-w)*r

def frames(f,t,u):
    X=[];W=[];P=[]
    for i in range(0,len(t),4):
        tt=t[i:i+4];x,w=f.rows(tt,u)
        bank=Bank(f.g,f.ch,tt,u,f.ax,f.h);v,vt,vu,h,qt,qu=bank.fields(f.c);r,_,a,*_=f.ch.reference(v,f.ch.fixed_radius,f.c,False)
        X.append(x);W.append(w);P.append(np.stack((v,h,a,r),axis=-1).reshape(len(tt),len(u),4))
    return np.concatenate(X,axis=1),np.concatenate(W,axis=0),np.concatenate(P,axis=0)

class MaterialPhysical:
    def __init__(self,f,t,u,X,W,P,model):
        self.f=f;self.t=t;self.u=u;self.X=X;self.W=W;self.P=P;self.model=model
        self.base=StreamFrame(t,u,X,W,BANDS_ALL,M)
    def frame(self,c):
        out=[]
        for i in range(0,len(self.t),12):
            v,h,a,r=self.P[i:i+12].reshape(-1,4).T
            K=self.model.K(v,h,c,a,r,lambda v:profiles(self.f,v));out.append(np.linalg.inv(K).reshape(-1,len(self.u),2,2))
        W=self.W@np.concatenate(out,axis=0)
        return StreamFrame(self.t,self.u,self.X,W,BANDS_ALL,M)
    def material_rows(self,z,c,fr):
        ii,jj,tag=fr.row_indices;mask=tag<2;i,j,select=ii[mask],jj[mask],1-tag[mask]
        # Matrix-free longitude and meridian derivatives at the true current world.
        Y=self.base.selected(z,i,j);W=self.W[i,j];T,U=Y[1],Y[2]
        D=np.stack((T*W[:,0,0,None]+U*W[:,1,0,None],T*W[:,0,1,None]+U*W[:,1,1,None]),axis=1);G=D@D.swapaxes(-1,-2)
        v,h,a,r=self.P[i,j].T;K,der=self.model.differentials(v,h,c,a,r,lambda v:profiles(self.f,v,True))
        vals,J=eigen_rows(G,K,der)
        return vals[np.arange(len(i)),select],J[np.arange(len(i)),select]
    def diag(self,z,c):
        frame=self.frame(c);return frame.diag(z)
def optimize_step(chart,z,c,count,enable_world):
    fr=chart.frame(c);(G,K,D),(ev,kk,dd)=fr.linear(z);vv,J=chart.material_rows(z,c,fr)
    if np.max(abs(vv-ev))>2e-10:raise ArithmeticError('changed relative Gram definition')
    sx=projector(fr);G=G@sx;K=K@sx;D=D@sx
    term=np.exp(23*(abs(ev)/max(abs(ev))-1));imp=np.abs((term*np.sign(ev))@G/term.sum())+.07*np.max(abs(G[abs(ev)>.96*max(abs(ev))]),axis=0)
    ix=np.union1d(np.argsort(imp)[-92:],np.arange(count%11,len(z),11)) if enable_world else np.array([],int)
    nwin=chart.model.width
    width=np.repeat([min(1.,(r-l)/.15) for l,r in chart.model.bands],chart.model.modes)
    sy=np.r_[width,np.tile(1/np.maximum(1,np.arange(1,1+chart.model.modes)/3),len(chart.model.bands))]
    J=J*sy
    g=np.column_stack((G[:,ix],J));k=np.column_stack((K[:,ix],np.zeros((len(K),len(c)))));d=np.column_stack((D[:,ix],np.zeros((len(D),len(c)))))
    m,n=g.shape;old=fr.diag(z);wallk=3.892032;wallr=1.2846225
    kc=(kk>wallk-.21) if enable_world else np.zeros(len(kk),dtype=bool)
    dc=(dd>wallr-.014) if enable_world else np.zeros(len(dd),dtype=bool)
    A=sparse.vstack([np.c_[g,-np.ones(m)],np.c_[-g,-np.ones(m)],np.c_[k[kc],np.zeros(kc.sum())],np.c_[d[dc],np.zeros(dc.sum())],sparse.eye(n+1)],format='csc')
    rhs=np.r_[-ev,ev,wallk-kk[kc],wallr-dd[dc]]
    H=g.T@g/m+np.diag(np.r_[np.full(len(ix),.00007),np.full(len(c),.000004)])
    best=None
    for tau in (.22,.055):
        trust=np.r_[np.full(len(ix),.045),np.full(len(c),tau)]
        lo=np.r_[np.full(len(rhs),-np.inf),-trust,0.];up=np.r_[rhs,trust,old[0]*1.002]
        solver=osqp.OSQP();solver.setup(P=sparse.block_diag((H,sparse.csc_matrix((1,1))),format='csc'),q=np.r_[g.T@ev/m,1.],A=A,l=lo,u=up,max_iter=2400,eps_abs=1.5e-7,eps_rel=6e-7,verbose=False)
        sol=solver.solve();del solver
        if sol.x is None or sol.info.status_val not in (1,2,7) or not np.all(np.isfinite(sol.x)):continue
        dz=sx[:,ix]@sol.x[:len(ix)];ds=sy*sol.x[len(ix):-1]
        for factor in (1.,.5,.20,.075,.025):
            trial=z+factor*dz;s=c+factor*ds
            ca,cb=chart.model.global_bounds(s)
            if min(ca,cb)<=Q(1,2):continue
            actual=chart.diag(trial,s)
            if actual[0]>=old[0]-1.e-9 or enable_world and (actual[2]>wallk+3e-7 or actual[3]>wallr+3e-8):continue
            if best is None or actual[0]<best[0][0]:best=actual,trial,s,float(ca),float(cb),factor
    if best:
        print(json.dumps(dict(stage='candidate',iteration=count,allow_physical=enable_world,number_xyz=len(ix),physical_change=float(max(abs(best[1]-z))),shear_change=float(max(abs(best[2]-c))),gram=best[0].tolist(),radial_monotone=best[3],angular_monotone=best[4],fraction=best[5])),flush=True)
        return best[1],best[2]
    print(json.dumps(dict(stage='no_step',iteration=count,allow_physical=enable_world,Gram=old.tolist())),flush=True);return z,c
def holdouts(chart,states,grids,root):
    result=[]
    for name,t,u in grids:
        scores=[dict(peak=-1.,k=-1.,rad=-1.) for v in states]
        for i in range(0,len(t),7):
            tt=t[i:i+7];x,w,p=frames(chart.f,tt,u);view=MaterialPhysical(chart.f,tt,u,x,w,p,chart.model)
            for rec,(z,c) in zip(scores,states):
                f=view.frame(c);d,(ev,_,_)=f.diag(z,True)
                if d[0]>rec['peak']:
                    e,l,j=np.unravel_index(abs(ev).argmax(),ev.shape);rec.update(peak=d[0],native=[tt[l],u[j]],branch=int(e))
                rec['k']=max(d[2],rec['k']);rec['rad']=max(d[3],rec['rad'])
        for rec in scores:rec['kD_sample']=2*rec['k']*rec['rad']
        item=dict(stage='fixed_gplus_holdout',grid=name,sites=[len(t),len(u)],values=scores);result.append(item)
        (root/f'{name}.json').write_text(json.dumps(item)+'\n');print(json.dumps(item),flush=True)
    return result

def precheck(f,z,model):
    t=np.array([.11464285714285716,.182957672,.3754184275081755,.08923911051063052]);u=np.array([.027240391996316563,.1324,.42,1.31])
    X,W,P=frames(f,t,u);v,h,a,r=P.reshape(-1,4).T
    fr=StreamFrame(t,u,X,W,BANDS_ALL,M);e=fr.values(fr.full(z),W)[0];peaks=np.max(abs(e),axis=0).diagonal()[:2]
    if np.max(abs(peaks-[.0038643664177828727,.0038701533708342677]))>3e-11:raise ValueError(('true 0280 peaks',peaks))
    rng=np.random.default_rng(3613);c=rng.normal(size=2*model.width)*.019;direction=rng.normal(size=len(c));direction/=np.linalg.norm(direction)
    K,J=model.differentials(v,h,c,a,r,lambda v:profiles(f,v,True));step=2.e-4
    fn=lambda x:model.K(v,h,x,a,r,lambda v:profiles(f,v))
    actual=(fn(c+step*direction)-fn(c-step*direction))/(2*step);err=np.max(abs(actual-J@direction))
    if err>3e-8 or np.max(abs(K-fn(c)))>1e-11:raise ValueError(('true nonzero shear derivative',err))
    print(json.dumps(dict(stage='verified_0280_and_nonzero_shear_jacobian',gplus=FIXED,actual_two_sites=peaks.tolist(),derivative_check=err)),flush=True)

def main():
    parser=argparse.ArgumentParser()
    for n in 'source warm collar state anchor frozen guide harmonic carrier metadata axial physical xyz xyzphysical cap output'.split():parser.add_argument(n,type=Path)
    args=parser.parse_args();out=args.output;out.mkdir(parents=True,exist_ok=False)
    for path,expected in ((args.axial,MAP),(args.physical,AXES),(args.frozen,SHOULDER),(args.xyz,XYZ),(args.xyzphysical,PHYSICAL),(args.cap,CAP)):
        if key(path)!=expected:raise ValueError(('wrong verified input',path))
    (out/'fixed-g.json').write_text(json.dumps(FIXED,sort_keys=True,indent=2)+'\n')
    g,ch,c=restored(args)
    with np.load(args.axial,allow_pickle=False) as src:f=JointFixed(g,ch,src['coordinates'],src)
    with np.load(args.xyz,allow_pickle=False) as sc:
        if str(sc['material_map'])!=MAP or str(sc['metric'])!=SHOULDER or not np.array_equal(sc['bands'],np.asarray(BANDS_ALL)) or sc['modes']!=M:raise ValueError('wrong 552 input ties')
        z=sc['coefficients'].copy()
    model=TargetShears();c=np.zeros(2*model.width);precheck(f,z,model)
    t,u=mesh(g);t=np.unique(np.r_[t,.11464285714285716,.182957672]);u=np.unique(np.r_[u,.027240391996316563,.1326249979803088])
    X,W,P=frames(f,t,u);chart=MaterialPhysical(f,t,u,X,W,P,model)
    zero=z.copy();states=[(z.copy(),c.copy())]
    def save(j):
        a,b=model.global_bounds(c)
        if min(a,b)<=0:raise ValueError('global material map regularity')
        name=out/f'shear-{j}.npz';tmp=name.with_suffix('.tmp.npz')
        np.savez_compressed(tmp,coefficients=z,material_shear=c,material_shear_bands=model.bands,material_shear_modes=model.modes,
                            underlying_axial_map=MAP,physical_start=XYZ,fixed_shoulder=SHOULDER,fixed_cap_profile=CAP,physical_bands=BANDS_ALL,physical_modes=M)
        tmp.replace(name)
        reused=bool(np.array_equal(z,zero));rec=dict(index=j,state=name.name,state_sha256=key(name),reuses_strict_0280_image=reused,axis_map=MAP,gplus=FIXED,
              radial_shear_derivative_lower=str(a),angular_shear_derivative_lower=str(b),material_jacobian_factor_lower=str(a*b),composed_native_jacobian_lower=str(a*b*Q(63845628,100000000)))
        if not reused:
            target=out/f'physical-{j}.npz';temporary=target.with_suffix('.tmp.npz')
            state_geometry(args.physical,temporary,z,MAP)
            with np.load(temporary,allow_pickle=False) as shape:
                geometry={k:shape[k] for k in ('parent','coefficients','scale','modes','bands')}
            np.savez_compressed(temporary,**geometry,underlying_axial_map=MAP,complete_registered_state_sha256=key(name),fixed_shoulder=SHOULDER,fixed_cap_profile=CAP)
            temporary.replace(target);rec.update(physical=target.name,physical_sha256=key(target))
        path=out/f'receipt-{j}.json';temporary=path.with_suffix('.tmp');temporary.write_text(json.dumps(rec)+'\n');temporary.replace(path);print(json.dumps(dict(stage='saved',**rec)),flush=True)
    save(0);old=chart.base.full(z);T,U=old[1],old[2];L=W[...,0,0,None]*T+W[...,1,0,None]*U;R=W[...,0,1,None]*T+W[...,1,1,None]*U
    schur=(L*L).sum(-1)-((L*R).sum(-1))**2/(R*R).sum(-1);i,j=np.unravel_index(abs(schur-1).argmax(),schur.shape)
    print(json.dumps(dict(stage='starting_geometry',guard=[len(t),len(u)],score=chart.diag(z,c).tolist(),any_angle_only_floor=float(abs(schur[i,j]-1)),floor_native=[t[i],u[j]],floor_material=P[i,j,:2].tolist())),flush=True)
    for n,move in enumerate((False,False,True)):
        zn,cn=optimize_step(chart,z,c,n,move)
        if np.array_equal(z,zn) and np.array_equal(c,cn):continue
        z,c=zn,cn;states.append((z.copy(),c.copy()));save(len(states)-1)
    t0,u0=original_grid(g,ch);xt=np.unique(np.r_[t,t[:-1]+.31*np.diff(t)]);xu=np.unique(np.r_[u,u[:-1]+.31*np.diff(u)])
    rr=holdouts(chart,states,[('canonical_shifted',t0,u0),('fresh',xt,xu)],out)
    winner=[j for j in range(1,len(states)) if all(e['values'][j]['peak']<e['values'][0]['peak'] for e in rr)]
    print(json.dumps(dict(stage='two_grid_improvements',indices=winner,physical_certification_required=[j for j in winner if not np.array_equal(states[j][0],zero)],full_gplus=FIXED)),flush=True)
if __name__=='__main__':main()
