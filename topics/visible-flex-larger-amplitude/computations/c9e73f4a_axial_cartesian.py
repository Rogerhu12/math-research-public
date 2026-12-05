"""Fit all three mirror-compatible physical coordinates of an authenticated fixed axial material map."""
import hashlib,json
from pathlib import Path
import numpy as np
from scipy import sparse
import osqp
from c9e73f4a_native_cartesian import BANDS,RELEASE,ORDER,Frame,restored
from c9e73f4a_native_exchange import StreamFrame,original_grid
from scipy.interpolate import BSpline,CubicSpline
from fractions import Fraction as Q
from c9e73f4a_native_cartesian import world
from c9e73f4a_axial_columns import WorldBank,Bank,Axes,AxialCarrier,fg
class JointFixed:
    def __init__(self,g,ch,c,st):
        self.g=g;self.ch=ch;self.c=c;ar=ch.R;self.ax=Axes();self.ax.coeff[:]=st['physical']
        self.h=AxialCarrier.__new__(AxialCarrier);self.h.s=CubicSpline(st['carrier_t'],st['carrier'],axis=0);self.h.k=2*np.arange(21)
        self.ref=BSpline(ar.t,ar.c@np.column_stack((c[ch.nv+ch.nq:ch.nv+ch.nq+ch.nr],c[-ch.nr:])),ar.k)
        t=np.array([.0029,.1,.2284090909090909,.341,.701]);u=np.array([0.,.44,1.43])
        bank=Bank(g,ch,t,u,self.ax,self.h);vals=np.asarray(bank.fields(c));v,vt,vu,_,qt,qu=vals
        rr,_,aa,*_=ch.reference(v,ch.fixed_radius,c,False);ww=np.linalg.inv(np.stack([aa*vt,aa*vu,rr*qt,rr*qu],axis=-1).reshape(-1,2,2))
        Y,W=self.rows(t,u);T,U=Y[1:3];I=np.stack([(T*T).sum(-1),(T*U).sum(-1),(U*U).sum(-1)]).reshape(3,-1)
        err=max(np.max(abs(W.reshape(-1,2,2)-ww)),np.max(abs(I-bank.I)))
        print('axial material and physical Gram crosscheck',float(err),flush=True)
        if err>3e-11:raise ArithmeticError('axial reconstruction')
    def rows(self,t,u):
        g,ch,c=self.g,self.ch,self.c
        old=ch.basis;ch.basis=lambda t,u:([],[])
        try:b=WorldBank(g,ch,t,u)
        finally:ch.basis=old
        ff=[]
        for B,k,coef,odd in [(ch.V,ch.k,c[:ch.nv],False),(ch.Q,ch.k[1:],c[ch.nv:ch.nv+ch.nq],True)]:
            C=coef.reshape(-1,len(k));p=k[:,None]*u
            T=np.sin(p) if odd else np.cos(p);D=k[:,None]*(np.cos(p) if odd else -np.sin(p))
            a=fg.meridian(B,t)@C;d=fg.meridian(B,t,1)@C;ff.extend([(a@T).ravel(),(d@T).ravel(),(a@D).ravel()])
        v,vt,vu,hh,qt,qu=b.base+np.stack(ff)
        cols=[self.ax.jets(t,u,*k) for k in ORDER];p0,pt,pu=[d.ravel() for d in cols[:3]]
        for j,(a,at,au) in enumerate(self.h.fields(t,u)):
            a,at,au=[vv.ravel() for vv in (a,at,au)]
            if j==0:v+=a*p0;vt+=at*p0+a*pt;vu+=au*p0+a*pu
            else:hh+=a*p0;qt+=at*p0+a*pt;qu+=au*p0+a*pu
        p=self.ref(np.clip(v,ch.R.t[0],1.))*(v>=ch.R.t[0])[:,None]
        w=fg.cut(v,ch.flat,.91)[0];R=w*ch.fixed_radius+(1-w)*(ch.rho+ch.L*(1-v))+p[:,0];A=ch.L+p[:,1]
        w=fg.cut(v,ch.hard,ch.transition)[0];R=w*ch.fixed_radius+(1-w)*R;A=w*ch.L+(1-w)*A
        M=np.stack([A*vt,A*vu,R*qt,R*qu],axis=-1).reshape(-1,2,2);W=np.linalg.inv(M).reshape(len(t),len(u),2,2)
        if not np.all(np.isfinite(W)):raise ValueError('material frame')
        X=world(g,t,u);X[...,0]+=np.stack(cols);return X,W
    def frame(self,t,u,bands):
        ww=[];xx=[]
        for j in range(0,len(t),8):
            x,w=self.rows(t[j:j+8],u);xx.append(x);ww.append(w)
        return StreamFrame(t,u,np.concatenate(xx,axis=1),np.concatenate(ww,axis=0),bands)



M=8
NEW=((.027,.069),(.066,.151),(.083,.194),(.086,.262),(.125,.235),(.175,.306),(.245,.45),(.334,.65))
BANDS_ALL=BANDS+RELEASE+NEW

def mesh(g):
    t0=np.unique(np.r_[np.linspace(0,1,121),g.base.ends,g.sp.t,g.conformal_breaks,.08923911051063052,.04522727272727273,.3754184275081755])
    u0=np.unique(np.r_[np.linspace(0,np.pi/2,121),.11802316506648582,.8283917099791759,.07376869063175646])
    node=(1-np.cos(np.arange(13)*np.pi/12))/2
    t=np.unique(np.r_[t0,t0[:-1]+.5*np.diff(t0),*[a+(b-a)*node for a,b in BANDS_ALL],.12375,.13075757575757574,.0029296875,.046886,.120925,.182856,.228409090909,.13075757575757574])
    u=np.unique(np.r_[u0,u0[:-1]+.5*np.diff(u0),21.75*np.pi/512,.22252948,.7723,1.496,.1324])
    return t,u

def recon(f,t,u):
    X=[];W=[]
    for i in range(0,len(t),5):
        xx,ww=f.rows(t[i:i+5],u);X.append(xx);W.append(ww)
    return StreamFrame(t,u,np.concatenate(X,axis=1),np.concatenate(W,axis=0),BANDS_ALL,M)

def projector(p):
    """Width-squared normal control and width tangential control in thin waist bands."""
    nr=len(p.bands);S=np.eye(p.n)
    for k,(a,b) in enumerate(p.bands):
        h=min(1.,(b-a)/.10)
        if h==1.:continue
        ii=np.argmin(abs(p.t-(a+b)/2));D=p.X[2,ii,:,1:];D=D/np.linalg.norm(D,axis=1)[:,None]
        # Fourier coefficients of an odd material shift times the true Cartesian tangent.
        phase=2*p.u[:,None]*np.arange(1,M+1);tau=np.sin(phase)
        yz=np.vstack([np.linalg.lstsq(p.T[j][0],tau*D[:,j-1,None],rcond=None)[0] for j in (1,2)])
        q,sv,_=np.linalg.svd(yz,full_matrices=False);q=q[:,sv>1e-8]
        i0=k*M+np.arange(M);ii=np.r_[nr*M+i0,2*nr*M+i0]
        S[np.ix_(i0,i0)]=h*np.eye(M)
        S[np.ix_(ii,ii)]=h*h*np.eye(2*M)+(h-h*h)*(q@q.T)
    return S

def cut_bundle(p,z,transform):
    """True upper Gram and globally valid affine lower Gram on actual physical sites."""
    i,j,k=p.row_indices
    ij=np.unique(np.column_stack((i[k<2],j[k<2])),axis=0)
    # Keep the full preselected peak rows. Each divides into two material directions.
    i,j=ij.T;H=p.selected(z,i,j);W=p.W[i,j];T,U=H[1],H[2]
    base=np.stack((T*W[:,0,0,None]+U*W[:,1,0,None],T*W[:,0,1,None]+U*W[:,1,1,None]),axis=1)
    n=len(i);nc=transform.shape[1];der=np.zeros((n,2,3,nc));block=p.n//3
    for d in range(3):
        h=transform[d*block:(d+1)*block]
        at=(p.B[1][i,:,None]*p.T[d][0][j,None,:]).reshape(n,block)@h
        au=(p.B[0][i,:,None]*p.T[d][1][j,None,:]).reshape(n,block)@h
        for e in range(2):der[:,e,d,:]=at*W[:,0,e,None]+au*W[:,1,e,None]
    g=np.einsum('pic,pjc->pij',base,base)-np.eye(2)
    def cuts(x,eps,tol=4e-8):
        dz=np.einsum('picj,j->pic',der,x);world=base+dz
        upper=np.einsum('pic,pjc->pij',world,world)-np.eye(2)
        b=np.einsum('pic,pjc->pij',base,dz);aff=g+b+b.transpose(0,2,1)
        ue,uv=np.linalg.eigh(upper);le,lv=np.linalg.eigh(aff)
        high=ue[:,1]-eps;low=-le[:,0]-eps;rows=[];bounds=[]
        for margin,v,sign,dd,val in ((high,uv[:,:,1],1,world,ue[:,1]),(low,lv[:,:,0],-1,base,le[:,0])):
            take=np.nonzero(margin>tol)[0]
            if not len(take):continue
            if len(take)>180:take=take[np.argpartition(margin[take],-180)[-180:]]
            vv=v[take];physical=np.einsum('pi,pic->pc',vv,dd[take])
            J=sign*2*np.einsum('pi,pc,picj->pj',vv,physical,der[take],optimize=True)
            rows.append(np.c_[J,-np.ones(len(take))]);bounds.append(J@x-sign*val[take])
        if not rows:return None
        return sparse.csc_matrix(np.vstack(rows)),np.concatenate(bounds)
    return cuts
def fit_step(p,z,it,start):
    """Exchange whole-grid eigenvalue and physical curvature rows in a reduced Cartesian basis."""
    (Gs,Ks,Ds),(a,k,d)=p.linear(z)
    S=projector(p);Gs,Ks,Ds=[b@S for b in (Gs,Ks,Ds)]
    n=p.n;old=p.diag(z);weight=np.exp((abs(a)/abs(a).max()-1)*28)
    # Rank directions by predicted reduction in the signed active Gram branches and maximum available response.
    coef=np.abs((weight*np.sign(a))@Gs)/weight.sum()+np.max(np.abs(Gs[abs(a)>.95*abs(a).max()]),axis=0)*.09
    strongest=np.argsort(coef)[-156:];order=np.arange(n)
    cover=order[(order+it*59)%7==0];idx=np.union1d(strongest,cover);G,K,D=Gs[:,idx],Ks[:,idx],Ds[:,idx];cnt=len(idx)
    m=len(a);wall_k=3.892032;wall_r=1.2846225
    kkeep=(k>.95*wall_k)|(k+np.sum(np.abs(K),axis=1)*.10>wall_k-.001)
    dkeep=(d>wall_r-.012)|(d+np.sum(np.abs(D),axis=1)*.10>wall_r-.001)
    K,k=K[kkeep],k[kkeep];D,d=D[dkeep],d[dkeep]
    matrix=sparse.vstack([np.c_[G,-np.ones(m)],np.c_[-G,-np.ones(m)],np.c_[K,np.zeros(len(k))],np.c_[D,np.zeros(len(d))],sparse.eye(cnt+1)],format='csc')
    target=np.r_[-a,a,wall_k-k,wall_r-d]
    H=(G.T@G)/m+.00006*np.eye(cnt);grad=G.T@a/m;cuts=cut_bundle(p,z,S[:,idx])
    params=(.09,.025);best=None
    for trust in params:
        A=matrix;lo=np.r_[np.full(len(target),-np.inf),np.full(cnt,-trust),0.];up=np.r_[target,np.full(cnt,trust),1.001*old[0]]
        for exchange in range(3):
            solver=osqp.OSQP()
            solver.setup(P=sparse.block_diag([H,sparse.csc_matrix((1,1))],format='csc'),q=np.r_[grad,1.],A=A,l=lo,u=up,eps_abs=2e-7,eps_rel=7e-7,max_iter=1800,verbose=False)
            res=solver.solve();del solver
            if res.x is None or res.info.status_val not in (1,2,7) or not np.all(np.isfinite(res.x)):break
            update=cuts(res.x[:-1],res.x[-1])
            if update is None:break
            uv,rh=update;A=sparse.vstack([A,uv],format='csc');lo=np.r_[lo,np.full(len(rh),-np.inf)];up=np.r_[up,rh]
        if res.x is None or res.info.status_val not in (1,2,7) or not np.all(np.isfinite(res.x)):continue
        dz=S[:,idx]@res.x[:-1]
        for alpha in (1.,.5,.25,.1,.04,.012):
            trial=z+alpha*dz;new=p.diag(trial)
            if new[0]>old[0]-2e-9 or new[2]>wall_k+5e-7 or new[3]>wall_r+3e-8:continue
            if best is None or new[0]<best[0][0]:best=(new,trial,trust,alpha)
    if best:
        print(json.dumps(dict(stage='accepted',iteration=it,trust=best[2],alpha=best[3],physical_parameters=len(z),reduced=len(idx),Gram=best[0].tolist(),delta_from_seed=float(np.max(abs(best[1]-start))))),flush=True)
        return best[1]
    print(json.dumps(dict(stage='blocked',iteration=it,diag=old.tolist(),reduced=len(idx))),flush=True);return z

def preflight(f,g,physical,origin):
    t=np.array([0.,2.**-22,.0029,.031,.13,.258,.477,.709,.971,1.]);u=np.array([0.,.089,.41,1.093,np.pi/2])
    world_check,white=f.rows(t,u);old=np.stack(g.world_jets(t,u)).transpose(0,2,3,1)
    with np.load(physical,allow_pickle=False) as a:
        bands=tuple(map(tuple,a['bands']));m=int(a['modes'])
        co=np.array([float(Q(v)) for v in a['coefficients'].ravel()])*float(Q(a['scale'].item()))/.0015
    packet_shape=Frame(t,u,old,white,bands,m).full(co)
    errors=np.max(np.abs(packet_shape-world_check),axis=(1,2,3))
    if not np.all(np.isfinite(errors)) or np.max(errors)>3e-10:raise ArithmeticError(('six Cartesian jets disagree',errors))
    radial=np.unique(np.r_[np.linspace(0,1,121),g.base.ends,g.sp.t,g.conformal_breaks,.08923911051063052,.04522727272727273,.3754184275081755])
    angle=np.unique(np.r_[np.linspace(0,np.pi/2,121),.11802316506648582,.8283917099791759,.07376869063175646])
    t=np.unique(np.r_[radial,.5*(radial[:-1]+radial[1:])]);u=np.unique(np.r_[angle,.5*(angle[:-1]+angle[1:])]);peak=0.
    for j in range(0,len(t),7):
        X,W=f.rows(t[j:j+7],u);ev,_,_=Frame.values(X,W);peak=max(peak,float(np.max(abs(ev))))
    target=.003882864244547843 if origin.startswith('36750e87') else .0038828642302691
    if (len(t),len(u))!=(519,247) or not np.isfinite(peak) or abs(peak-target)>3e-11:raise ArithmeticError(('519 baseline',peak,target))
    print(json.dumps(dict(stage='verified_actual_axial_input',map=origin,grid=[len(t),len(u)],peak=peak,expected=target,six_jets=errors.tolist())),flush=True)

def state_geometry(axis,out,z,origin):
    with np.load(axis,allow_pickle=False) as a:
        if str(a['parent'])!='2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f':raise ValueError('axial physical parent')
        ka=int(a['modes']);r0=len(a['bands']);kb=len(BANDS_ALL);m=max(ka,M)
        C=np.full((3,r0+kb,m),Q(0),dtype=object);rat=np.vectorize(Q,otypes=[object])
        C[:,:r0,:ka]=rat(a['coefficients'].reshape(3,r0,ka))*Q(a['scale'].item())
        C[:,r0:,:M]=rat(z.reshape(3,kb,M))*Q(.0015)
        bands=np.vstack([a['bands'],BANDS_ALL])
        np.savez_compressed(out,parent=a['parent'],coefficients=C.astype(str),scale=1,modes=m,bands=bands,material_map=origin,metric='58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686')

def survey_final(f,g,ch,t,u,z,start):
    at,au=original_grid(g,ch)
    xt=np.unique(np.r_[t,t[:-1]+.213*np.diff(t)]);xu=np.unique(np.r_[u,u[:-1]+.213*np.diff(u)])
    for name,tt,uu in [('canonical_shifted',at,au),('independent',xt,xu)]:
        states=[np.zeros_like(start),start,z];rec=[dict(peak=-1.,kappa=-1.,radius=-1.) for _ in states]
        for j in range(0,len(tt),6):
            ti=tt[j:j+6];X,W=f.rows(ti,uu);sf=StreamFrame(ti,uu,X,W,BANDS_ALL,M)
            for result,co in zip(rec,states):
                diag,(ev,cur,rad)=sf.diag(co,True)
                if diag[0]>result['peak']:
                    e,i,h=np.unravel_index(np.abs(ev).argmax(),ev.shape);result.update(peak=diag[0],at=[ti[i],uu[h]],branch=int(e))
                result['kappa']=max(result['kappa'],diag[2]);result['radius']=max(result['radius'],diag[3])
        for result in rec:result['kD']=2*result['kappa']*result['radius']
        print(json.dumps(dict(stage=name,sites=[len(tt),len(uu)],unchanged_axial_input=rec[0],initial=rec[1],final=rec[2])),flush=True)


def main():
    import argparse
    parser=argparse.ArgumentParser()
    for name in 'source warm collar state anchor frozen guide harmonic carrier metadata axial physical output'.split():parser.add_argument(name,type=Path)
    parser.add_argument('--donor',type=Path);parser.add_argument('--multiplier',default='1/4');parser.add_argument('--rounds',type=int,default=4)
    parser.add_argument('--audit-state',type=Path);parser.add_argument('--defer-audit',action='store_true')
    args=parser.parse_args()
    if not args.audit_state:args.output.mkdir(parents=True,exist_ok=False)
    g,ch,cc=restored(args);key=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    origin=key(args.axial)
    lineage={'c92f8219ab802784820c7435cbaa29d72149994f7423da6f017bc915169354d3':'14afb1fb22428c96618e7f8e58ee60ff8a7419d2964173e8c2816ec47197816e',
             '36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4':'8b3392ada77bbd309ac270aa874a21efb2e6cbfa4e01d9d8b62a540aa7d5f09e'}
    if lineage.get(origin)!=key(args.physical):raise ValueError('axial state and physical orientation')
    with np.load(args.axial,allow_pickle=False) as st:f=JointFixed(g,ch,st['coordinates'],st)
    preflight(f,g,args.physical,origin)
    state=np.zeros((3,len(BANDS_ALL),M));base=key(args.state);metric=key(args.frozen)
    if args.donor:
        with np.load(args.donor,allow_pickle=False) as old:
            if str(old['parent'])!=base or str(old['metric'])!=metric or int(old['modes'])!=6 or not np.array_equal(old['bands'],np.asarray(BANDS+RELEASE)):raise ValueError('donor conventions')
            state[:,:len(BANDS+RELEASE),:6]=float(Q(args.multiplier))*old['coefficients'].reshape(3,len(BANDS+RELEASE),6)
    start=state.ravel().copy();z=start.copy();t,u=mesh(g)
    if args.audit_state:
        with np.load(args.audit_state,allow_pickle=False) as st:
            if str(st['parent'])!=base or str(st['material_map'])!=origin or str(st['metric'])!=metric or int(st['modes'])!=M or not np.array_equal(st['bands'],np.asarray(BANDS_ALL)):raise ValueError('saved complete checkpoint')
            z=st['coefficients']
        survey_final(f,g,ch,t,u,z,start);return
    p=recon(f,t,u)
    def save(it):
        state=args.output/('state-'+str(it)+'.npz');physical=args.output/('physics-'+str(it)+'.npz')
        st=state.with_suffix('.tmp.npz');ph=physical.with_suffix('.tmp.npz')
        np.savez_compressed(st,coefficients=z,bands=BANDS_ALL,modes=M,parent=base,material_map=origin,metric=metric)
        state_geometry(args.physical,ph,z,origin);st.replace(state);ph.replace(physical)
        receipt=dict(index=it,state=state.name,state_sha256=key(state),physical=physical.name,physical_sha256=key(physical),material_map=origin,metric=metric)
        target=args.output/('receipt-'+str(it)+'.json');tmp=target.with_suffix('.tmp')
        tmp.write_text(json.dumps(receipt)+'\n');tmp.replace(target)
        print(json.dumps(dict(stage='saved',**receipt)),flush=True)
    save(0)
    print(json.dumps(dict(stage='initial',grid=[len(t),len(u)],diag=p.diag(z).tolist(),donor=key(args.donor) if args.donor else None,multiplier=args.multiplier,source=origin,metric=metric)),flush=True)
    count=0
    for it in range(args.rounds):
        trial=fit_step(p,z,it,start)
        if np.array_equal(trial,z):continue
        z=trial;count+=1;save(count)
    print(json.dumps(dict(stage='last_saved_state',index=count,metrics=p.diag(z).tolist())),flush=True)
    if not args.defer_audit:survey_final(f,g,ch,t,u,z,start)
if __name__=='__main__':main()
