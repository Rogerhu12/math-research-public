"""Correct the actual c515277c closed field with genuine Cartesian variations.

The complete input metric and all scalar parameters are frozen. Added physical
fields have two zero jets at waist and pole. The previous Darboux objective
does not stand in for the actual induced Gram tensor on any trial. This is
one nonround cap and its reflection, not a completed movie.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solveh_banded
import r940_continue_the_repaired_compact_field_by_factoring_the_actual_three_jet_jacobian as base
LD=base.LD
ext=base.ext
prior=base.prior

def wire(x):
    if isinstance(x,np.floating): return float(x)
    if isinstance(x,np.integer): return int(x)
    if isinstance(x,np.bool_): return bool(x)
    if isinstance(x,np.ndarray): return x.tolist()
    raise TypeError(type(x).__name__)
def emit(tag,q):print(tag,json.dumps(q,allow_nan=False,default=wire),flush=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def basis(y,t,n,k):
    # Quintic space with uniform intervals; drop first and last three
    # B-splines. At the pole 1-y=O(r^2), so every added harmonic is O(r^6).
    knots=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
    S=BSpline(knots,np.eye(n+5)[:,3:-3],5,extrapolate=False)
    B=S(y);D=S(y,1)
    m=np.arange(1,2*k,2);even=np.arange(0,2*k+1,2)
    freq=np.r_[m,m,even];axis=np.repeat([0,1,2],[k,k,k+1])
    angle=t[:,None]*freq[None,:];sine=axis==1
    C=np.where(sine,np.sin(angle),np.cos(angle))
    T=freq[None,:]*np.where(sine,np.cos(angle),-np.sin(angle))
    return B,D,C,T,axis

def tensor(P,Q):
    a=np.einsum("ijk,ijk->ij",P,P)-1
    c=np.einsum("ijk,ijk->ij",Q,Q)-1
    b=np.einsum("ijk,ijk->ij",P,Q)
    return np.stack((a,b,c),axis=-1)

def cost(H):
    a,b,c=H.transpose(2,0,1)
    return .5*abs(a+c)+np.hypot(.5*(a-c),b)

def movement(U,Z):
    B,D,C,T,axis=U
    def apply(J,V):
        JV=J@Z
        return np.stack([JV[:,axis==d]@V[:,axis==d].T for d in range(3)],axis=2)
    return apply(B,C),apply(D,C),apply(B,T)

class Grid:
    def __init__(self,C,y,nt,order,tag):
        self.y=np.r_[0.,y];self.t=2*np.pi*np.arange(nt)/nt;self.tag=tag
        info,V=C.evaluate(np.r_[self.y,1.],nt,order,centered=True)
        self.X=V["xyz"][:-1].copy();self.pole=V["xyz"][-1,0].copy()
        self.dy=V["derivative_y"][:-1].copy();self.dt=V["derivative_theta"][:-1].copy()
        y=self.y;r=np.sqrt((1-y)*(1+y)*(1+y*y))
        field=C.shape.fields(y,np.array([0.,np.pi/2]))
        mass=np.asarray(field["m"],float).reshape(len(y),-1)[:,0]
        self.h=np.hypot(2*mass,2*y**3/r);self.r=r
        self.P=self.dy/self.h[:,None,None];self.Q=self.dt/r[:,None,None]
        H=tensor(self.P,self.Q)
        if np.max(abs(H-V["relative_gram_error"][:-1]))>5e-12:
            raise ArithmeticError("fixed metric mismatch in the actual Cartesian reconstruction")
        self.start=self.price(H)
        self.initial_seam=info["latitude_position_seam_roundoff"]
        emit("CARTESIAN_BASE",dict(label=tag,shape=[len(y)+1,nt],start=self.start,base_info=info))

    def price(self,H):
        E=cost(H);i,j=np.unravel_index(E.argmax(),E.shape)
        return dict(peak=float(E[i,j]),rms=float(np.sqrt(np.mean(E*E))),
            at=[float(self.y[i]),float(self.t[j])],
            components=np.max(abs(H),axis=(0,1)).tolist(),
            extrema=[float(H[i,j,0]),float(H[i,j,1]),float(H[i,j,2])])

    def stage(self,n,k):
        self.U=basis(self.y,self.t,n,k)
    def normalized_increment(self,Z):
        dX,dY,dT=movement(self.U,Z)
        return dX,dY/self.h[:,None,None],dT/self.r[:,None,None]
    def trial(self,V,a):
        return self.price(tensor(self.P+a*V[1],self.Q+a*V[2]))
    def advance(self,V,a):
        self.X+=a*V[0];self.P+=a*V[1];self.Q+=a*V[2]
        self.dy=self.P*self.h[:,None,None];self.dt=self.Q*self.r[:,None,None]
        return self.price(tensor(self.P,self.Q))
    def audit(self,fields):
        for n,k,Z in fields:
            self.stage(n,k);self.advance(self.normalized_increment(Z),1.)
        return self.price(tensor(self.P,self.Q))

def linear_rows(P,Q,C,T,axis):
    A=P[:,axis]*C;B=Q[:,axis]*C
    F=P[:,axis]*T;G=Q[:,axis]*T
    z=np.zeros_like(A)
    return np.vstack((2*A,np.sqrt(2.)*B,z)),np.vstack((z,np.sqrt(2.)*F,2*G))

def assemble(grid,power):
    # Lower triangular radial blocks retain ALL cross terms between the
    # two derivatives; each radial sample touches at most six consecutive
    # radial basis functions. Full angular scan in every nonlinear price.
    B,D,C,T,axis=grid.U;J=len(axis);nr=B.shape[1]
    blocks=np.zeros((6,nr,J,J));rhs=np.zeros((nr,J))
    H=tensor(grid.P,grid.Q);E=cost(H);peak=E.max()
    weights=.08+.92*(E/max(peak,1e-18))**power
    # On a full period both signs of every metric shear are retained.
    for i in range(len(grid.y)):
        active=np.flatnonzero((B[i]!=0)|(D[i]!=0))
        if not len(active):continue
        R,S=linear_rows(np.asarray(grid.P[i],float),np.asarray(grid.Q[i],float),C,T,axis)
        a=D[i,active]/grid.h[i];b=B[i,active]/grid.r[i]
        f=np.asarray((H[i]*[1.,np.sqrt(2.),1.]).T.ravel(),float)
        w=np.asarray(np.tile(weights[i],3),float)
        rw=R.T*w;sw=S.T*w
        H11=rw@R;H12=rw@S;H22=sw@S
        rhs[active]-=np.outer(a,rw@f)+np.outer(b,sw@f)
        il,jl=np.tril_indices(len(active));d=active[il]-active[jl];j=active[jl]
        def add(x,y,G):blocks[d,j]+=(x[il]*y[jl])[:,None,None]*G
        add(a,a,H11);add(a,b,H12);add(b,a,H12.T);add(b,b,H22)
    band=np.zeros((6*J,nr*J),order="F")
    for d in range(6):
        low,high=np.indices((J,J));keep=d*J+low-high>=0
        low=low[keep];high=high[keep]
        for j in range(nr-d):
            band[d*J+low-high,j*J+high]=blocks[d,j,low,high]
    return band,rhs,peak

def band_gate(grid,band,rhs,power,peak):
    rng=np.random.default_rng(49106121);Z=rng.normal(size=rhs.shape)
    _,P,Q=grid.normalized_increment(Z);H=tensor(grid.P,grid.Q)
    # Perturbing a true position field is exactly quadratic in its scalar amplitude.
    j=tensor(grid.P+P,grid.Q+Q)-tensor(grid.P-P,grid.Q-Q)
    j*=np.array([.5,.5*np.sqrt(2.),.5])
    wt=.08+.92*(cost(H)/max(peak,1e-18))**power
    ref=float(np.sum(wt[:,:,None]*j*j))
    lin=-float(np.sum(wt[:,:,None]*j*H*np.array([1.,np.sqrt(2.),1.])))
    v=Z.ravel();quad=float(band[0]@(v*v))
    for i in range(1,min(len(band),len(v))):
        quad+=2*float(band[i,:-i]@(v[:-i]*v[i:]))
    differences=[abs(quad-ref)/max(ref,1.),abs(float(rhs.ravel()@v)-lin)/max(1e-8,abs(lin))]
    emit("ACTUAL_CARTESIAN_DIRECTION_GATE",dict(relative=differences,block_columns=Z.shape[1],unknowns=Z.size))
    if differences[0]>3e-9 or differences[1]>3e-6:raise ArithmeticError(("band packing or physical derivative",differences))

def solve(band,rhs,damping):
    reg=band.copy(order="F")
    diag=reg[0].copy()
    reg[0]+=damping*np.maximum(diag,1e-8*diag.max())
    u=solveh_banded(reg,rhs.ravel().copy(),lower=True,overwrite_ab=True,check_finite=True)
    return u.reshape(rhs.shape)

def persist(out,name,fields,ancestor):
    data={"source_sha256":ancestor,"levels":np.array([(n,k) for n,k,Z in fields],dtype=np.int64).reshape(-1,2),
          "convention":"add all quintic physical fields, same original c515277c fixed metric; no fitted profile"}
    for i,(_,_,Z) in enumerate(fields):data["coefficients_%02d"%i]=Z
    f=out/(name+".npz");np.savez_compressed(f,**data)
    return dict(file=f.name,bytes=f.stat().st_size,sha256=sha(f))

def shape_sample(G):
    # A diagnostic only, from derivatives of the actual registered position.
    # Spectral angular derivative, nonuniform degree-six radial interpolation.
    T=G.dt;Y=G.dy
    use=np.flatnonzero((G.y>.01)&(G.y<.995))
    use=use[(use>=3)&(use+3<len(G.y))]
    ntheta=len(G.t);freq=np.fft.rfftfreq(ntheta,1./ntheta)
    def dt(x):return np.fft.irfft(np.fft.rfft(x,axis=1)*(1j*freq)[None,:,None],n=ntheta,axis=1)
    normal=np.cross(Y,T);normal/=np.linalg.norm(normal,axis=2)[:,:,None]
    dot=lambda x,y:np.einsum('ijk,ijk->ij',x,y)
    B=dot(normal,dt(Y))[use];C=dot(normal,dt(T))[use]
    A=[]
    for i in use:
        sl=slice(i-3,i+4);q=G.y[sl]-G.y[i];u=max(abs(q))
        a=np.linalg.solve(np.vander(q/u,7,increasing=True).T,np.eye(7)[:,1])/u
        yy=np.einsum('i,ijk->jk',a,Y[sl]);A.append((yy*normal[i]).sum(1))
    A=np.array(A)
    E=dot(Y,Y)[use];F=dot(Y,T)[use];H=dot(T,T)[use];W=E*H-F*F
    mean=(H*A-2*F*B+E*C)/(2*W);K=(A*C-B*B)/W
    val=abs(mean)+np.sqrt(np.maximum(0,mean**2-K));i,j=np.unravel_index(val.argmax(),val.shape)
    return dict(sample=float(val.max()),where=[float(G.y[use[i]]),float(G.t[j])],
        label="interior numerical shape diagnostic only; extrapolation to seam, pole or continuous reach not used")

def summary(grid):
    return dict(Gram=grid.price(tensor(grid.P,grid.Q)),shape=shape_sample(grid),
         radius=float(max(np.linalg.norm(grid.pole),np.linalg.norm(grid.X,axis=2).max())),
         reflected_chord=float(np.max(abs(abs(grid.X[:,0,2])-abs(grid.X[:,len(grid.t)//4,2])))),
         waist_radial_horizontal=float(abs(grid.dy[0,:,:2]).max()),
         waist_speed=float(abs(np.linalg.norm(grid.dt[0],axis=1)-1).max()))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    began=time.monotonic();file=Path(cfg["repair_state"]);ancestor=sha(file)
    if ancestor!=cfg["repair_state_sha256"] or np.finfo(LD).nmant<112:raise ArithmeticError("actual 113-bit parent")
    data=np.load(file,allow_pickle=False);K,N=int(data["K"]),int(data["N"])
    if (K,N)!=(48,260):raise ArithmeticError("unexpected actual basis")
    kn=data["radial_knots_decimal"].astype(LD);strings=data["background_integral_parameters_decimal"]
    y,_=prior.quadrature(kn,4)
    P=base.PClass(ext.Profile(),K,N,data["controls"],str(data["amplitude"]),strings.astype(LD),kn,y)
    P.background_decimal=strings
    z=data["local_state_decimal"].astype(LD)
    if abs(P.pole_amplitude(z)-P.amplitude)>LD("1e-28"):raise ArithmeticError("parent amplitude")
    modes=4*K+20
    cap=ext.HalfTurn(P.controlled,np.asarray(z,float),K,N,modes=modes,samples=4*modes+64,
                    position=prior.HybridPosition(P,z))
    # The old 811 by 952 grid is the guard, not the entire acceptance diagnostic.
    def yy(n,o):return (1-np.cos(np.pi*(np.arange(n)+o)/n))/2
    guard=Grid(cap,yy(809,.451),952,8,"c515-original-guard")
    if abs(guard.start["peak"]-cfg["actual_returned_peak"])>5e-11:
        raise ArithmeticError(("failed to restore the actual Cartesian peak",guard.start))
    work=Grid(cap,np.sort(np.r_[(np.arange(1024)+.397)/1024,yy(201,.713),.8666184313467933]),cfg["angles"],8,"work")
    independent=Grid(cap,yy(1153,.619),1280,9,"independent")
    fields=[];levels=[];trials=[]
    current=[g.start for g in [work,guard,independent]]
    for n,k,steps in cfg["levels"]:
        for g in [work,guard,independent]:g.stage(n,k)
        stage=np.zeros((n-1,3*k+1));summary_start=current;accepted=0
        for step in range(steps):
            power=0 if step==0 else min(5,step+1)
            band,rhs,peak=assemble(work,power)
            if step==0:band_gate(work,band,rhs,power,peak)
            start=max(a["peak"] for a in current[:2])
            best=None
            for reg in cfg["damping"]:
                try:Z=solve(band,rhs,reg)
                except np.linalg.LinAlgError:continue
                increments=[g.normalized_increment(Z) for g in [work,guard]]
                dv=max(float(abs(x).max()) for V in increments for x in V)
                scale=min(1.,cfg["maximum_first_jet_step"]/max(1e-20,dv))
                for half in range(cfg["halvings"]):
                    t=scale*2.**(-half)
                    result=[g.trial(V,t) for g,V in zip([work,guard],increments)]
                    val=max(q["peak"] for q in result)
                    trials.append(dict(n=n,k=k,step=step,damping=reg,scale=t,work_guard=val))
                    if val<start*(1-1e-7) and (best is None or val<best[0]):
                        best=(val,t*Z,reg,t,result)
                    if half and val>start*2:continue
                    if val<start*.90:break
                if best is not None and best[0]<start*.18:break
            del band
            if best is None:
                emit("CARTESIAN_NO_ACCEPT",dict(n=n,k=k,step=step,start=start));break
            val,V,reg,t,result=best
            inc=independent.normalized_increment(V);additional=independent.trial(inc,1.)
            if additional["peak"]>max(a["peak"] for a in current)*(1+1e-5):
                emit("CARTESIAN_INDEPENDENT_VETO",dict(n=n,k=k,step=step,actual=additional));break
            current=[g.advance(g.normalized_increment(V),1.) for g in [work,guard]]
            current.append(independent.advance(inc,1.));stage+=V;accepted+=1
            state=persist(out,"cartesian-actual-progress",fields+[(n,k,stage)],ancestor)
            emit("CARTESIAN_ACCEPT",dict(n=n,k=k,step=step,reg=reg,t=t,current=current,state=state))
        if accepted:fields.append((n,k,stage.copy()))
        snapshot=persist(out,"cartesian-level-%d-%d"%(n,k),fields,ancestor)
        row=dict(n=n,k=k,accepted=accepted,initial=summary_start,final=current,member=snapshot)
        levels.append(row);emit("CARTESIAN_LEVEL",row)
        (out/"nested-cartesian-progress.json").write_text(json.dumps(dict(levels=levels,trials=trials),indent=2,allow_nan=False,default=wire)+"\n")
    final=persist(out,"actual-final-frozen-cartesian-state",fields,ancestor)
    # A fourth layout sees none of the trial decisions; it evaluates the literal sum.
    audit=Grid(cap,yy(1367,.231),1424,9,"unseen")
    audit.audit(fields)
    report=dict(parent=ancestor,frozen_profile=data["controls"].tolist(),beta=str(z[-1]),
        levels=levels,final=final,guard=summary(guard),unseen=summary(audit),elapsed_seconds=time.monotonic()-began,
        status="actual physical corrections over a fixed parent metric; one finite static cap, no all-time or reach inference")
    (out/"actual-cartesian-frozen-gram.json").write_text(json.dumps(dict(report,trials=trials),indent=2,allow_nan=False,default=wire)+"\n")
    emit("ACTUAL_FROZEN_CARTESIAN_FINAL",report)
if __name__=="__main__":main()
