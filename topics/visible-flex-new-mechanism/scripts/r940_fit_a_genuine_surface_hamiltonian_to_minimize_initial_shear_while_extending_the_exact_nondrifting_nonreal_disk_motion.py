"""Fit an area-preserving tangential Hamiltonian against physical intrinsic shear on the entire fixed cap."""
import json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.spatial import cKDTree
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import read
def outer(a,b):return np.einsum("...i,...j->...ij",a,b)
def unit(a):return a/np.linalg.norm(a,axis=-1,keepdims=True)
def spline(a):
    return make_interp_spline(np.arange(len(a)+1)*2*np.pi/len(a),np.concatenate([a,a[:1]],axis=0),k=7,bc_type="periodic")
def choose_centers(X,W,count):
    u=np.linspace(0,len(W),32,endpoint=False).astype(int)
    inner=W[u,0];outer=inner+.42*W[u,1]
    v=[X[np.argmax(np.linalg.norm(X-X.mean(axis=0),axis=1))]];dist=np.full(len(X),np.inf)
    for j in range(count-1):
        dist=np.minimum(dist,np.sum((X-v[-1])**2,axis=1));v.append(X[np.argmax(dist)])
    return np.vstack([inner,outer,v,v[::3]]),np.r_[np.full(len(u),.85),np.full(len(u),1.),np.full(len(v),1.55),np.full(len(v[::3]),2.7)]
class Hamiltonian:
    def __init__(self,W,centers,scale,inner=.055,outer_width=.445):
        self.center=centers;self.scale=scale;self.a=inner;self.b=outer_width
        C,T,U,SS,SU,UU=W.transpose(1,0,2);P=3.999;N=unit(np.cross(T,U));Eu=unit(U)
        ps=np.sum(SU*Eu,axis=1);n=np.sum(SS*N,axis=1);m=np.sum(SU*N,axis=1)/P;k=np.sum(UU*N,axis=1)/P**2
        self.P=P;self.Ps=float(ps.mean());self.K=float(np.mean(n*k-m*m));self.C=spline(C);self.T=spline(T);self.D=spline(P*(-self.K+n*n))
        q=np.arange(8192)*2*np.pi/8192;self.tree=cKDTree(self.C(q));self.nu=len(q)
    def chart(self,X):
        u=self.tree.query(X)[1]*2*np.pi/self.nu
        for _ in range(4):
            C=self.C(u);Cu=self.C(u,1);Cuu=self.C(u,2);z=X-C
            den=(Cu*Cu-z*Cuu).sum(axis=1)
            u+=np.clip((z*Cu).sum(axis=1)/np.maximum(1.,den),-.012,.012)
        u%=2*np.pi;C=self.C(u);Cu=self.C(u,1);Cuu=self.C(u,2);Cuuu=self.C(u,3)
        v=X-C;d2=np.sum(v*v,axis=1);den=np.sum(Cu*Cu-v*Cuu,axis=1)
        use=d2<self.b**2
        if np.any(den[use]<1):raise ArithmeticError("lost physical rim projection")
        den=np.maximum(den,1.);du=Cu/den[:,None]
        ddu=(outer(Cuu,du)+outer(du,Cuu)+((v*Cuuu-3*Cu*Cuu).sum(axis=1))[:,None,None]*outer(du,du))/den[:,None,None]
        T=self.T(u);Tu=self.T(u,1);Tuu=self.T(u,2)
        ell=(v*T).sum(axis=1);el_u=(v*Tu-Cu*T).sum(axis=1)
        el_uu=(v*Tuu-2*Cu*Tu-Cuu*T).sum(axis=1)
        ell1=T+el_u[:,None]*du
        ell2=outer(Tu,du)+outer(du,Tu)+el_uu[:,None,None]*outer(du,du)+el_u[:,None,None]*ddu
        d=self.D(u);dp=self.D(u,1);dpp=self.D(u,2)
        h=self.P*ell+.5*self.Ps*ell**2+d*ell**3/6
        he=self.P+self.Ps*ell+d*ell**2/2;hu=dp*ell**3/6
        h1=he[:,None]*ell1+hu[:,None]*du
        h2=he[:,None,None]*ell2+hu[:,None,None]*ddu+(self.Ps+d*ell)[:,None,None]*outer(ell1,ell1)
        h2+=(dp*ell**2/2)[:,None,None]*(outer(ell1,du)+outer(du,ell1))+(dpp*ell**3/6)[:,None,None]*outer(du,du)
        width=self.b**2-self.a**2
        z=np.clip((d2-self.a**2)/width,0,1);one=1-z
        # Degree seven keeps the global field C3 at both support edges.
        gate=1-z**4*(35-84*z+70*z*z-20*z**3)
        df=-140*z**3*one**3/width;ddf=-420*z*z*one*one*(1-2*z)/width**2
        d1=2*v;d2h=2*np.eye(3)[None,:,:]-2*outer(Cu,du)
        g1=df[:,None]*d1;g2=ddf[:,None,None]*outer(d1,d1)+df[:,None,None]*d2h
        return h,h1,h2,gate,g1,g2
    def free_basis(self,X):
        n=len(X);y=X[:,None,:]-self.center[None,:,:];d2=np.sum(y*y,axis=-1)
        s=1/self.scale**2;z=np.maximum(0,1-d2*s);B=z**5
        g=(-10*s*z**4)[:,:,None]*y
        H=(80*s*s*z**3)[:,:,None,None]*outer(y,y)+(-10*s*z**4)[:,:,None,None]*np.eye(3)
        pv=[np.ones(n)];pg=[np.zeros((n,3))];pH=[np.zeros((n,3,3))]
        for j in range(3):
            ej=np.broadcast_to(np.eye(3)[j],(n,3))
            pv.append(X[:,j]);pg.append(ej);pH.append(np.zeros((n,3,3)))
        for j in range(3):
            for k in range(j,3):
                ej,ek=np.eye(3)[j],np.eye(3)[k]
                pv.append(X[:,j]*X[:,k]);pg.append(ej*X[:,k,None]+ek*X[:,j,None])
                pH.append(np.broadcast_to(np.outer(ej,ek)+np.outer(ek,ej),(n,3,3)))
        return np.column_stack([np.column_stack(pv),B]),np.concatenate([np.stack(pg,axis=1),g],axis=1),np.concatenate([np.stack(pH,axis=1),H],axis=1)
    def jets(self,X,coeff=None):
        h,h1,h2,w,g,G=self.chart(X);B,Bg,BH=self.free_basis(X)
        if coeff is not None:
            b=B@coeff;b1=np.einsum("nki,k->ni",Bg,coeff);b2=np.einsum("nkij,k->nij",BH,coeff)
            F=w*h+(1-w)*b;F1=w[:,None]*h1+(1-w)[:,None]*b1+(h-b)[:,None]*g
            F2=w[:,None,None]*h2+(1-w)[:,None,None]*b2+(h-b)[:,None,None]*G+outer(g,h1-b1)+outer(h1-b1,g)
            return F,F1,F2
        fix1=w[:,None]*h1+h[:,None]*g
        fix2=w[:,None,None]*h2+h[:,None,None]*G+outer(g,h1)+outer(h1,g)
        gB=(1-w)[:,None,None]*Bg-B[:,:,None]*g[:,None,:]
        hB=(1-w)[:,None,None,None]*BH-B[:,:,None,None]*G[:,None,:,:]-outer(g[:,None,:],Bg)-outer(Bg,g[:,None,:])
        return np.concatenate([fix1[:,None,:],gB],axis=1),np.concatenate([fix2[:,None,:,:],hB],axis=1)
def actual_operator(ham,p):
    X=p["V"];N=p["normal"];E=p["local_frame"];B=p["nominal_shape_operator"];rows=[]
    for i in range(0,len(X),192):
        sl=slice(i,i+192);g,h=ham.jets(X[sl]);normal=np.einsum("nki,ni->nk",g,N[sl])
        H=np.einsum("nai,nkij,nbj->nkab",E[sl],h,E[sl])+normal[:,:,None,None]*B[sl,None,:,:]
        rows.append(np.stack([H[:,:,0,0]-H[:,:,1,1],2*H[:,:,0,1]],axis=1))
    return np.concatenate(rows)
def main(cfg,out):
    tic=time.perf_counter();p=read("mesh.zip",cfg["mesh"],"complete-free-world-cap-and-true-native-circle-0.npz")
    hard=read("mesh.zip",cfg["mesh"],"whole-nine-phase-genuine-native-hard-rim-and-open-smooth-buffer.npz")
    W=hard["W"][0,0];C,r=choose_centers(p["V"],W,cfg["far_centers"]);H=Hamiltonian(W,C,r,cfg["inner"],cfg["outer"])
    m=actual_operator(H,p);base=m[:,:,0];A=m[:,:,1:];w=np.maximum(p["area_weight"],1e-12);w/=w.sum()
    co=np.zeros(A.shape[2]);s=np.linalg.norm(base,axis=1);best=None;history=[];actual=[]
    for j in range(cfg["rounds"]+1):
        v=base+np.einsum("nic,c->ni",A,co);shear=np.linalg.norm(v,axis=1)
        rms=float(np.sqrt(np.sum(w*shear**2)));rank=float(np.quantile(shear,.995));val=.55*shear.max()+.35*rank+.10*rms
        row=dict(iter=j,rms=rms,maximum=float(shear.max()),p99=float(np.quantile(shear,.99)),p995=rank,
                 objective=float(val),worst_material=int(np.argmax(shear)))
        history.append(row);print("TRUE_FREE_HAMILTONIAN_SHEAR",json.dumps(row),flush=True)
        if best is None or val<best[0]:best=(val,co.copy(),shear.copy(),j)
        if j==cfg["rounds"]:break
        boost=np.ones(len(w)) if j==0 else np.minimum(1e5,np.maximum(.4,shear/max(rank,1e-8))**(2+min(j,6)))
        wt=np.sqrt(w*boost);M=(A*wt[:,None,None]).reshape(-1,len(co));rhs=(-base*wt[:,None]).ravel()
        # Scaled Tikhonov maintains an auditable solution when free fields are redundant.
        scale=np.maximum(np.linalg.norm(M,axis=0),1e-6);MM=M/scale
        gram=MM.T@MM;gram.flat[::len(co)+1]+=cfg["ridge"]
        nxt=np.linalg.solve(gram,MM.T@rhs)/scale
        if j:co=.55*nxt+.45*co
        else:co=nxt
    _,co,s,j=best
    np.savez_compressed(out/"whole-smooth-cap-hamiltonian-coefficients.npz",centers=C,radii=r,co=co,shear=s,
            initial_unoptimized=base,sensor_world=p["V"],area_weight=w,inner=H.a,outer=H.b,chosen_iter=j,
            native_P=H.P,native_Ps=H.Ps,native_K=H.K)
    # Check the ambient first and second derivatives on genuinely occupied collar and far points.
    chosen=np.argsort(np.abs(p["nearest_native_distance"]-.13))[:5].tolist()+np.argsort(-s)[:5].tolist()
    x=p["V"][chosen];normal=unit(np.array([[.73,-.44,.51]]))[0];val,g,G=H.jets(x,co);audit=[]
    for z in (3e-4,1e-4,3e-5):
        a,ga,_=H.jets(x+z*normal,co);b,gb,_=H.jets(x-z*normal,co)
        audit.append([z,float(np.max(np.abs((a-b)/(2*z)-g@normal))),float(np.max(np.abs((ga-gb)/(2*z)-np.einsum("nij,j->ni",G,normal))))])
    result=dict(sensor=len(w),fields=len(co),chosen=history[j],unoptimized=history[0],history=history,
                native_Ps=H.Ps,native_K=H.K,actual_fd=audit,seconds=time.perf_counter()-tic)
    (out/"summary.json").write_text(json.dumps(result,indent=2));print("COMPLETE_HAMILTONIAN_FIELD",json.dumps({k:v for k,v in result.items() if k!="history"}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
