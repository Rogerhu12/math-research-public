"""Correct the actual attained macro-time cap in its full finite tangent-Gram pencils and principal-curvature rows."""
from pathlib import Path
import json
import sys
import numpy as np
import clarabel
from scipy import sparse
from r940_evaluate_all_six_physical_jets_of_the_attained_fifth_cap_movie_at_paired_material_sites_and_on_its_saved_depth_continuation import ScatteredWorld,basis,normalized,raw
from r940_fit_positive_time_dependent_complete_material_disks_to_the_true_scattered_cap_worlds_with_one_fixed_initial_metric import pole,verify_parent,inverse_frame,report,TAU
from r940_fit_each_current_orthonormal_tangent_frame_with_integrable_space_time_fields_on_the_clamped_third_jet_movie import cardinal,curvature,metrics,selection,price

def sine_wave(y,u,depth,width,angle,phase):
    z,g,h=cardinal((y-depth)/width)
    a=np.cos(angle*u+phase);b=-angle*np.sin(angle*u+phase)
    return np.stack((z*a,g*a/width,z*b,h*a/width**2,g*b/width,-angle**2*z*a),axis=1)*(40*width**2)

def spatial(P,state,m):
    y,u=P.y,P.u
    centers=np.array([(i,j) for i in range(-m-1,m+2) for j in range(-m-1,m+2) if max(abs(i)-2,0)**2+max(abs(j)-2,0)**2<m*m])
    B=basis(P,state.world.d,slice(None),m,centers)
    lo=state.window[0];width=.065
    z=np.clip((y-lo)/width,0,1)
    h=z**3*(10-15*z+6*z*z);hp=30*z*z*(1-z)**2/width;hpp=60*z*(1-z)*(1-2*z)/width**2
    data=raw(P.w,B)
    w=h[:,None,None]*data
    w[:,1]+=hp[:,None]*data[:,0]
    w[:,3]+=2*hp[:,None]*data[:,1]+hpp[:,None]*data[:,0]
    w[:,4]+=hp[:,None]*data[:,2]
    # The narrow supports release curvature between the literal collar and the older chart's radial mask.
    local=[sine_wave(y,u,d,l,k,p) for d,l in ((.032,.012),(.078,.024),(.187,.061)) for k in (0,1,2,3,4) for p in ([0.] if k==0 else [0.,np.pi/2])]
    phi=normalized(P.w,np.concatenate((w,np.stack(local,axis=-1)),axis=-1))
    x,dx,_=cardinal(-centers[:,0]);z,dz,_=cardinal(-centers[:,1])
    ep=np.column_stack((m*np.stack((dx*z,x*dz)),np.zeros((2,len(local)))))
    return phi,ep

class Table:
    def __init__(self,state,n,m,nt,S0,S1):
        self.S0=S0;self.S1=S1;self.r=state.world.D/10
        base_y=(np.arange(n)+.5)/n;base_u=TAU*(np.arange(m)+.5)/m
        mt=report(state.root,'actual-depth-dependent-forward-full-cap-world.json')['retained']
        ys=np.unique(np.r_[0.,base_y,[q['where'][0] for q in mt],[q['focal_where'][0] for q in mt],np.arange(1,16)/256,1-5e-7])
        us=np.unique(np.r_[base_u,[q['where'][1] for q in mt],[q['focal_where'][1] for q in mt]])
        yi,ui=np.meshgrid(ys,us,indexing='ij');self.shape=yi.shape;self.y=yi.ravel();self.u=ui.ravel()
        self.times=np.linspace(S0,S1,nt);self.q=np.linspace(0,1,nt)
        base=[[] for t in self.times];weights=[];left=[];D=[[] for i in range(6)]
        for i in range(0,len(self.y),100):
            sl=slice(i,i+100)
            Q=state.patch(self.y[sl],self.u[sl]);P=Q.sites
            phi,self.ep=spatial(P,state,5)
            weights.extend(P.w[0]*P.w[1]*np.isin(self.y[sl],base_y)*np.isin(self.u[sl],base_u))
            left.extend(Q.left)
            for j in range(6):D[j].append(sparse.csr_matrix(phi[:,j]))
            for j,t in enumerate(self.times):base[j].extend(Q.at(t))
        self.base=np.asarray(base);self.left=np.asarray(left);self.L=inverse_frame(self.left[:,1:3])
        self.D=[sparse.vstack(v,format='csr') for v in D]
        self.n=self.D[0].shape[1];self.P0=inverse_frame(pole(state,0.))
        self.poles=np.stack([pole(state,t) for t in self.times])
        a=self.left[:,1:3];magnitude=np.linalg.norm(np.cross(a[:,0],a[:,1]),axis=1)
        weights=magnitude*np.array(weights);self.area_weight=weights/weights.sum()
    def zero(self):return np.zeros((2,self.n,3))
    def additions(self,C):
        return np.array([np.stack([d@c for d in self.D],axis=1) for c in C])
    def states(self,C,balls):
        ds=self.additions(C);out=[];E=[];F=[];vol=[]
        for j,q in enumerate(self.q):
            tw=np.array([q,4*q*(1-q)])
            X=self.base[j]+tw[0]*ds[0]+tw[1]*ds[1]
            p,e,f=price(np.stack((self.left,X)),self.r,balls)
            T=self.L@X[:,1:3]
            area=self.area_weight@np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
            cp=tw[0]*C[0]+tw[1]*C[1]
            pe=self.P0@(self.poles[j]+self.ep@cp)
            pole_error=abs(np.linalg.eigvalsh(pe@pe.T)-1).max()
            i=int(e.argmax());g=max(p['peak'],float(pole_error))
            p.update(peak=g,s=float(self.times[j]),where=[float(self.y[i]),float(self.u[i])] if g==p['peak'] else [1.,0.],area_ratio=float(area))
            out.append(p);E.append(e);F.append(f[1]);vol.append(float(area))
        return out,np.asarray(E),np.asarray(F),np.asarray(vol)

def merit(M,rows):
    peak=max(v['peak'] for v in rows)
    excess=max(0.,max(max(x['focal'])-.995+.012*q for x,q in zip(rows,M.q)))
    return peak+.40*excess
def objective(M,rows):
    p,tip,g=metrics(rows)
    return merit(M,rows),p,tip,g

def solve(M,C,rows,E,F,trust):
    n=C.size;forms=[];rhs=[];cones=[]
    H=sparse.eye(n,format='csr')*.25;f=np.zeros(n)
    ds=M.additions(C)
    def con(A,b,kind):
        forms.append(sparse.csc_matrix(A));rhs.extend(np.asarray(b).ravel());cones.append(kind)
    def row_array(A,tail):
        return sparse.hstack((A,sparse.csr_matrix(tail)),format='csr')
    def lift(D,tw):return sparse.kron(sparse.csr_matrix(tw[None]),sparse.csr_matrix(D),format='csr')
    def pencil(tangent,pair,tw):
        # dT uses the same linear world coefficients in both Loewner bounds.
        nctl=pair.shape[1]; dT=np.zeros((2,3,nctl,3))
        for a in range(3):dT[:,a,:,a]=pair
        dT=dT.reshape(2,3,3*nctl)
        dg=np.einsum('iac,ja->ijc',dT,tangent);dg+=dg.swapaxes(0,1).copy()
        G=tangent@tangent.T-np.eye(2)
        sym=lambda X:np.stack(((X[0,0]+X[1,1])/2,(X[0,0]-X[1,1])/2,X[0,1]))
        for sign in (1,-1):
            tail=np.zeros((3,3));tail[0,0]=-1.
            if sign==-1:tail[0,1]=1.
            con(row_array(lift(-sign*sym(dg),tw),tail),sign*sym(G),clarabel.SecondOrderConeT(3))
        # One common shear-square bound v: (v+1,v-1,2vec(dT)) is a Lorentz row.
        d=lift(-2*dT.reshape(6,-1),tw)
        tail=np.zeros((8,3));tail[:2,1]=-1
        con(row_array(sparse.vstack((sparse.csr_matrix((2,n)),d)),tail),[1.,-1.,0.,0.,0.,0.,0.,0.],clarabel.SecondOrderConeT(8))
    for j,q in enumerate(M.q):
        if q==0:continue
        tw=np.array([q,4*q*(1-q)])
        X=M.base[j]+tw[0]*ds[0]+tw[1]*ds[1]
        act=selection(M,E[j],4)
        # Normalize to the actual fixed initial tangent frame.
        ph=np.stack([M.D[k][act].toarray() for k in (1,2)],axis=1)
        B=M.L[act]@ph;T=M.L[act]@X[act,1:3]
        for t,d in zip(T,B):pencil(t,d,tw)
        cp=tw[0]*C[0]+tw[1]*C[1]
        pencil(M.P0@(M.poles[j]+M.ep@cp),M.P0@M.ep,tw)
        ids=selection(M,F[j],5)
        phi=np.stack([v[ids].toarray() for v in M.D],axis=1)
        K,d=curvature(X[ids],phi,M.r)
        if len(d):
            tail=np.zeros((len(d),3));tail[:,2]=-1
            con(row_array(lift(K,tw),tail),d+.010-.012*q,clarabel.NonnegativeConeT(len(d)))
        # Independent global area row from the same world; quadrature is only a construction load.
        T=M.L@X[:,1:3];G=T@T.swapaxes(1,2)
        J=np.sqrt(np.linalg.det(G));dir=np.linalg.solve(G,T)
        W=M.area_weight*J;g=np.zeros((M.n,3))
        for a in (0,1):
            ww=W[:,None]*(M.L[:,0,a,None]*dir[:,0]+M.L[:,1,a,None]*dir[:,1])
            g+=M.D[1+a].T@ww
        g=lift(g.ravel()[None],tw)
        wt=.8/len(M.q)
        H+=wt*g.T@g
        f+=wt*(rows[j]['area_ratio']-1)*g.toarray().ravel()
    for sign in (1,-1):
        A=sparse.hstack((sign*sparse.eye(n),sparse.csr_matrix((n,3))),format='csr')
        con(A,np.full(n,trust),clarabel.NonnegativeConeT(n))
    v=np.zeros((2,3));v[0,1]=-1;v[1,2]=-1
    con(row_array(sparse.csr_matrix((2,n)),v),[0.,0.],clarabel.NonnegativeConeT(2))
    P=sparse.block_diag((H,sparse.csc_matrix((3,3))),format='csc')
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=100
    sol=clarabel.DefaultSolver(sparse.triu(P,format='csc'),np.r_[f,1.,.002,.40],sparse.vstack(forms,format='csc'),np.array(rhs),cones,cfg).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):return None,str(sol.status)
    return np.array(sol.x[:n]).reshape(C.shape),str(sol.status)

def acceptable(M,rows,parent):
    value,p,tip,g=objective(M,rows)
    return g[0]<1 and g[1]>0 and g[2]<1.000003 and g[3]>.999997 and p<=parent+.0001

def main(root,out):
    out.mkdir(exist_ok=True)
    S=ScatteredWorld(root);check=verify_parent(S)
    if S.extended<=S.T:raise ValueError('actual saved forward interval required')
    M=Table(S,36,49,7,S.T,S.extended);C=M.zero();rows,E,F,V=M.states(C,True)
    initial=objective(M,rows)
    print('REAL FORWARD SIX TRACES',check,'RESTORED',initial,'AREAS',V.tolist(),flush=True)
    accepted=[];hist=[];trust=.0018
    for j in range(12):
        d,status=solve(M,C,rows,E,F,trust)
        success=False
        if d is not None:
            for k in range(9):
                Z=C+2.**-k*d;r,e,fo,v=M.states(Z,False)
                if max(fo.ravel())>=1:continue
                if merit(M,r)>=merit(M,rows)-1e-7:continue
                r,e,fo,v=M.states(Z,True)
                if not acceptable(M,r,initial[1]):continue
                C,rows,E,F=Z,r,e,fo
                accepted.append(C.copy())
                np.savez_compressed(out/f'forward-physical-spatial-update-{len(accepted):02d}.npz',coeff=C,start=S.T,end=S.extended)
                hist.append((j,k,objective(M,r),v.tolist()))
                print('ACCEPTED FULL FINITE WORLD',hist[-1],flush=True);success=True;break
        trust=min(.003,trust*1.15) if success else trust*.48
        if not success:print('REJECTED FULL FINITE WORLD',j,status,trust,flush=True)
        if trust<3e-5:break
    fine=Table(S,77,97,19,S.T,S.extended)
    rr,_,_,v=fine.states(fine.zero(),True)
    old=objective(fine,rr);best=old[0];selected=None;held=[]
    for j,c in enumerate(accepted):
        r,_,_,area=fine.states(c,True);s=objective(fine,r)
        held.append((j,s,area.tolist()))
        if acceptable(fine,r,old[1]) and s[0]<best:
            best=s[0];selected=j
            np.savez_compressed(out/'selected-physical-correction-of-the-attained-forward-movie.npz',coeff=c,start=S.T,end=S.extended)
    ret=dict(parent=old,selected=selected,real_steps=hist,held=held,physical_end=S.extended,calibration=check,initial_area_ratio=v.tolist())
    (out/'forward-physical-complete-cap-return.json').write_text(json.dumps(ret))
    print('INDEPENDENT FORWARD WHOLE WORLD',json.dumps(ret),flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
