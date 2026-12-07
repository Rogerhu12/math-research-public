"""Integrate the optimized surface-area Hamiltonian on the actual registered complete cap and its tangent deformation."""
import json,math,sys,time
from pathlib import Path
import numpy as np
from r940_fit_a_genuine_surface_hamiltonian_to_minimize_initial_shear_while_extending_the_exact_nondrifting_nonreal_disk_motion import Hamiltonian,unit,outer,spline
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,read
from r940_shorten_the_actual_continuous_cap_routes_between_all_cropped_rim_stations_with_directed_terminal_chord_and_true_surface_prices import Field
class Flow:
    def __init__(self,sites,H,co,sign):
        self.S=Field(sites);self.H=H;self.co=co;self.sg=sign
        self.A=np.vstack([sites["nominal_native"]/Q,sites["exact_free"]])
        self.P=np.zeros((3,3));self.b=co[1:4].copy();self.fixed=co[0];j=4
        for a in range(3):
            for b in range(a,3):
                self.P[a,b]+=co[j]/2;self.P[b,a]+=co[j]/2;j+=1
        self.c=co[10:];self.resmax=0.;self.truemax=0.;self.normalmax=0.;self.unbracketed=0
    def jets(self,X):
        gs=[];hs=[]
        for left in range(0,len(X),384):
            x=X[left:left+384];y=x[:,None,:]-self.H.center
            s=1/self.H.scale**2;z=np.maximum(0,1-np.sum(y*y,axis=2)*s)
            k=-10*self.c*s*z**4;kk=80*self.c*s*s*z**3
            u=self.fixed+x@self.b+np.sum((x@self.P)*x,axis=1)+z**5@self.c
            g=self.b+2*x@self.P+np.einsum("nk,nki->ni",k,y)
            G=2*self.P[None]+np.einsum("nk,nki,nkj->nij",kk,y,y)+k.sum(axis=1)[:,None,None]*np.eye(3)
            near=self.H.tree.query(x)[0]<self.H.b+.012
            if np.any(near):
                h,h1,h2,w,w1,w2=self.H.chart(x[near]);delta=h-u[near];dg=h1-g[near]
                G[near]+=w[:,None,None]*(h2-G[near])+delta[:,None,None]*w2+outer(w1,dg)+outer(dg,w1)
                g[near]+=w[:,None]*dg+delta[:,None]*w1
            gs.append(g);hs.append(G)
        return np.vstack(gs),np.vstack(hs)
    def pos(self,X):
        yy,vals=self.S.read(X);vals=vals.copy();x=yy/Q
        for _ in range(3):
            use=np.abs(vals[:,0])>4.e-7
            if not use.any():break
            g=vals[use,1:4];den=np.sum(g*g,axis=1)
            if den.min()<.08:raise ArithmeticError("flow left the regular registered level")
            zz,v=self.S.read(x[use]-vals[use,0,None]*g/den[:,None]);x[use]=zz/Q;vals[use]=v
        self.resmax=max(self.resmax,float(np.abs(vals[:,0]).max()))
        self.unbracketed+=int(np.sum(vals[:,16]<0))
        if np.any(vals[:,16]>=0):self.truemax=max(self.truemax,float(vals[:,16].max()/Q))
        self.normalmax=max(self.normalmax,float(vals[:,17].max()/Q))
        return x,unit(vals[:,1:4]),vals
    def II(self,vals,N,E):
        ids=vals[:,8:16:2].astype(np.int64);wt=vals[:,9:16:2];mask=wt>1e-13
        ids=np.sort(np.where(mask,ids,-1));groups,inv=np.unique(ids,axis=0,return_inverse=True)
        proj=np.zeros((len(groups),3,3))
        for j in (2,3,4):
            sel=np.sum(groups>=0,axis=1)==j
            if not np.any(sel):continue
            p=self.A[groups[sel,-j:]];off=p[:,1:]-p[:,0,None]
            proj[sel]=np.linalg.pinv(off,rcond=2e-12)@off
        H=(np.eye(3)[None,:,:]-proj)/.905-proj/.995
        grad=np.linalg.norm(vals[:,1:4],axis=1)
        return -np.einsum("nia,nij,njb->nab",E,H[inv],E)/grad[:,None,None]
def transport(E,O,N):
    ax=np.cross(O,N);cs=np.sum(O*N,axis=1)
    if cs.min()<-.9:raise ArithmeticError("normal jump on integration step")
    x=E[:,:,0];t=np.cross(ax,x)
    x=x+t+np.cross(ax,t)/(1+cs)[:,None]
    x=unit(x-np.sum(x*N,axis=1)[:,None]*N)
    return np.stack([x,np.cross(N,x)],axis=2)
def exp2(A,dt):
    z=dt*dt*(A[:,0,0]**2+A[:,0,1]*A[:,1,0]);d=np.sqrt(abs(z));pos=z>=0
    f=np.empty(len(z));g=np.empty(len(z))
    f[pos]=np.cosh(d[pos]);g[pos]=1.;nz=pos&(d>1e-8);g[nz]=np.sinh(d[nz])/d[nz]
    f[~pos]=np.cos(d[~pos]);g[~pos]=np.sinc(d[~pos]/np.pi)
    return f[:,None,None]*np.eye(2)+dt*g[:,None,None]*A
def integrate(flow,X,per,stat=True):
    dt=np.pi/(32*per);X,N,values=flow.pos(X)
    x0=unit(np.cross(N,np.eye(3)[np.argmin(abs(N),axis=1)]));frame=np.stack([x0,np.cross(N,x0)],axis=2)
    J=np.broadcast_to(np.eye(2),(len(X),2,2)).copy()
    Y=[X.copy()];D=[frame.copy()];normals=[N.copy()];peaks=[];tru=[values[:,16:18].copy()]
    for it in range(8*per):
        g,_=flow.jets(X);v=flow.sg*np.cross(N,g)
        mid,nmid,val=flow.pos(X+dt*v/2)
        gm,H=flow.jets(mid);wm=flow.sg*np.cross(nmid,gm)
        E=transport(frame,N,nmid)
        sec=np.einsum("nia,nij,njb->nab",E,H,E)+np.sum(gm*nmid,axis=1)[:,None,None]*flow.II(val,nmid,E)
        mat=np.stack([-sec[:,1],sec[:,0]],axis=1)*flow.sg
        J=exp2(mat,dt)@J
        X,nnew,values=flow.pos(X+dt*wm)
        frame=transport(E,nmid,nnew);N=nnew
        peaks.append([float(np.linalg.norm(wm,axis=1).max()),
             float(np.hypot(sec[:,0,0]-sec[:,1,1],2*sec[:,0,1]).max())])
        if (it+1)%per==0:
            Y.append(X.copy());normals.append(N.copy());D.append(frame@J);tru.append(values[:,16:18].copy())
            if stat:
                np.savez_compressed(Path("result")/("buffered-flow-latest-complete-anchor.npz"),completed=it+1,frame=frame,J=J,X=X,N=N,Y=np.stack(Y),D=np.stack(D),normals=np.stack(normals),true_brackets=np.stack(tru),peaks=peaks)
                sv=np.linalg.svd(J,compute_uv=False)
                print("AREA_HAMILTONIAN_TIME",it+1,dt,float(sv[:,0].max()),float(np.quantile(sv[:,0],.99)),
                      float(np.max(np.abs(np.linalg.det(J)-1))),flush=True)
    return np.stack(Y),np.stack(D),np.stack(normals),np.stack(tru),np.asarray(peaks)
def main(cfg,out):
    tic=time.perf_counter();fit=read("fit.zip",cfg["fit"],"whole-smooth-cap-hamiltonian-coefficients.npz")
    cap=read("mesh.zip",cfg["mesh"],"complete-free-world-cap-and-true-native-circle-0.npz")
    hard=read("mesh.zip",cfg["mesh"],"whole-nine-phase-genuine-native-hard-rim-and-open-smooth-buffer.npz")
    sites=read("continuous.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz")
    guide=read("guide.zip",cfg["guide"],"moving-rigid-guide-and-true-native-two-jet-initializations.npz")
    W=hard["W"][0,0];sg=np.sign(np.median(np.sum(unit(np.cross(W[:,1],W[:,2]))*hard["N"][0,0],axis=1)))
    h=Hamiltonian(W,fit["centers"],fit["radii"],float(fit["inner"]),float(fit["outer"]))
    flow=Flow(sites,h,fit["co"],sg);ids=np.where(~np.isin(np.arange(len(cap["V"])),cap["boundary"]))[0]
    Y,D,N,err,pk=integrate(flow,cap["V"][ids],cfg["steps_per_anchor"]);sv=np.linalg.svd(D,compute_uv=False)
    aw=cap["area_weight"][ids];aw=aw/aw.sum();Gerr=np.max(np.abs(sv**2-1),axis=2)
    reports=[dict(time=j*np.pi/32,gram_peak=float(v.max()),gram_p99=float(np.quantile(v,.99)),gram_area_rms=float(np.sqrt(aw@(v*v))),
        min_sigma=float(sv[j,:,1].min()),max_sigma=float(sv[j,:,0].max()),det_error=float(np.max(abs(sv[j,:,0]*sv[j,:,1]-1))),
        worst_free_vertex=int(ids[np.argmax(v)])) for j,v in enumerate(Gerr)]
    whole=guide["collar"].copy();whole[:,ids]=Y
    # Independent finite differences move two actual initial tangential directions.
    order=np.argsort(Gerr[-1]);jj=order[np.r_[np.linspace(0,len(ids)-1,24,dtype=int),np.argmax(fit["shear"][ids])]]
    jj=np.unique(jj);eps=cfg["fd_width"];pts=np.concatenate([Y[0,jj]]+[Y[0,jj]+e*eps*D[0,jj,:,k] for k in (0,1) for e in (-1,1)])
    YY,DD,NN,_,_=integrate(flow,pts,2*cfg["steps_per_anchor"],stat=False)
    S=len(jj);part=YY[:,S:].reshape(9,2,2,S,3)
    fd=((part[:,:,1]-part[:,:,0])/(2*eps)).transpose(0,2,3,1)
    ref0=fd[0]
    # Align the independent projected perturbations to their actual first-frame components.
    at0=DD[0,:S].transpose(0,2,1)@ref0;cmp=DD[:,:S]@at0[None]
    dd=np.linalg.norm((fd-cmp).reshape(9,S,6),axis=2);refdiff=np.linalg.norm(YY[:,:S]-Y[:,jj],axis=2)
    actual_fd=dict(sites=S,initial_spatial_step=eps,terminal_error_median=float(np.median(dd[-1])),terminal_error_max=float(dd[-1].max()),
         refined_position_diff_median=float(np.median(refdiff[-1])),refined_position_diff_max=float(refdiff[-1].max()))
    np.savez_compressed(out/"complete-nine-time-area-preserving-nonreal-material-flow.npz",Y=whole,faces=guide["faces"],phase=guide["phase"],
        propagated_free_vertex_indices=ids,free_tangent_derivative=D,free_normal=N,raw_level_distance_and_normal_error_lattice=err,Q=Q,
        free_principal_stretches=sv,free_area_weight=aw,material_rim_indices=cap["boundary"],material_rim_angles=cap["material_u"],
        held_indices=ids[jj],held_refined_position=YY[:,:S],held_refined_tangential_D=DD[:,:S],held_difference_gradient=fd)
    res=dict(vertices=whole.shape[1],faces=len(guide["faces"]),integrated_free=len(ids),steps_per_anchor=cfg["steps_per_anchor"],
       normal_orientation=sg,world_queries=flow.S.queries,nominal_zero_residual=flow.resmax,max_true_level_distance_bracket=flow.truemax,
       max_reported_normal_uncertainty=flow.normalmax,unbracketed_queries=flow.unbracketed,independent_fd=actual_fd,
       max_velocity=float(pk[:,0].max()),max_seen_rate=float(pk[:,1].max()),reports=reports,seconds=time.perf_counter()-tic)
    flow.S.close();(out/"buffered-flow-latest-complete-anchor.npz").unlink(missing_ok=True);(out/"summary.json").write_text(json.dumps(res,indent=2));print("FULL_TRUE_HAMILTONIAN_FLOW",json.dumps(res),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
