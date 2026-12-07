"""Fit a full physical velocity to the first metric variation of the fixed nonreal C4 sphere."""
import json,sys,time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx
from r940_fit_a_genuine_surface_hamiltonian_to_minimize_initial_shear_while_extending_the_exact_nondrifting_nonreal_disk_motion import Hamiltonian,spline
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import read
def outer(x,y):return np.einsum("...i,...j->...ij",x,y)
def dot(x,y):return np.sum(x*y,axis=-1)
def rigid_guide(W):
    x=W[:,0];v=W[:,2];xc=x.mean(axis=0);vc=v.mean(axis=0);d=x-xc
    M=np.cross(np.broadcast_to(np.eye(3),(len(x),3,3)),d[:,None,:])
    w=np.linalg.lstsq(M.transpose(0,2,1).reshape(-1,3),(v-vc).ravel(),rcond=None)[0]
    return np.cross(w,np.eye(3)).T,vc-np.cross(w,xc)
class Motion:
    def __init__(self,W,centers,radii):
        self.W=W;self.h=Hamiltonian(W,centers,radii,0,.445);self.U=spline(W[:,2]);self.Us=spline(W[:,4]);self.SS=spline(W[:,3])
        self.A,self.b=rigid_guide(W)
    def components(self,x):
        h=self.h;u=h.tree.query(x)[1]*2*np.pi/h.nu
        for _ in range(5):
            p=h.C(u);cu=h.C(u,1);cuu=h.C(u,2);d=x-p
            u+=np.clip(dot(d,cu)/np.maximum(1.,dot(cu,cu)-dot(d,cuu)),-.014,.014)
        p=h.C(u);cu=h.C(u,1);cuu=h.C(u,2);T=h.T(u);z=x-p
        den=dot(cu,cu)-dot(z,cuu);r2=dot(z,z);inside=r2<h.b**2
        if np.any(den[inside]<1.):raise ArithmeticError("rim foot lost")
        du=cu/np.maximum(den,1.)[:,None];ell=dot(z,T);delu=dot(z,h.T(u,1))-dot(cu,T)
        de=T+delu[:,None]*du
        v=self.U(u);vs=self.Us(u);vss=self.SS(u,1)
        P=v+ell[:,None]*vs+.5*(ell**2)[:,None]*vss
        P1=outer(self.U(u,1)+ell[:,None]*self.Us(u,1)+.5*(ell**2)[:,None]*self.SS(u,2),du)
        P1+=outer(vs+ell[:,None]*vss,de)
        t=np.clip(r2/h.b**2,0,1)
        g=1-t**4*(35-84*t+70*t*t-20*t**3)
        dg=(-280*t**3*(1-t)**3/h.b**2)[:,None]*z
        rigid=x@self.A.T+self.b
        fixed=rigid+g[:,None]*(P-rigid)
        jac=self.A+g[:,None,None]*(P1-self.A)+outer(P-rigid,dg)
        # Independent Cartesian corrections vanish to second order exactly on the entire boundary.
        B,D,_=h.free_basis(x);basis=(1-g[:,None])*B
        grad=(1-g[:,None,None])*D-B[:,:,None]*dg[:,None,:]
        return fixed,jac,basis,grad
    def values(self,x,co):
        v=[];J=[]
        for i in range(0,len(x),240):
            fix,j,b,db=self.components(x[i:i+240])
            v.append(fix+b@co);J.append(j+np.einsum("kc,nki->nci",co,db))
        return np.vstack(v),np.vstack(J)
def matrix(m,X,frame):
    base=[];R=[]
    for i in range(0,len(X),240):
        y=X[i:i+240];E=frame[i:i+240];v,J,b,d=m.components(y)
        M=E@J@E.transpose(0,2,1);S=M+M.transpose(0,2,1)
        base.append(np.stack([S[:,0,0],S[:,1,1],2**.5*S[:,0,1]],axis=1))
        D=d@E.transpose(0,2,1)
        r0=2*D[:,:,0,None]*E[:,None,0];r1=2*D[:,:,1,None]*E[:,None,1]
        r2=2**.5*(D[:,:,0,None]*E[:,None,1]+D[:,:,1,None]*E[:,None,0])
        R.append(np.stack([r0,r1,r2],axis=1).reshape(len(y),3,-1))
    return np.vstack(base),np.vstack(R)
def peak(s):
    return np.abs((s[:,0]+s[:,1])/2)+np.hypot((s[:,0]-s[:,1])/2,s[:,2]/2**.5)
def stats(s,w,ids):
    return dict(n=len(ids),max=float(s[ids].max()),rms=float(np.sqrt(np.average(s[ids]**2,weights=w[ids]))),p99=float(np.quantile(s[ids],.99)),worst=int(ids[np.argmax(s[ids])]))
def solve(m,p,cfg):
    X=p["V"];w=np.maximum(1e-12,p["area_weight"]);base,R=matrix(m,X,p["local_frame"]);K=R.shape[-1]
    ind=np.arange(len(X));hold=ind[((ind*2654435761)%2**32)%5==2];train=np.setdiff1d(ind,hold)
    co=np.zeros(K);hist=[];best=None
    for j in range(cfg["rounds"]+1):
        residual=base+(R@co);s=peak(residual)
        T=stats(s,w,train);H=stats(s,w,hold);score=.55*T["max"]+.30*T["p99"]+.15*T["rms"]
        hist.append(dict(step=j,train=T,independent=H,score=score))
        if best is None or score<best[0]:best=(score,co.copy(),s.copy(),j)
        if j==cfg["rounds"]:break
        boost=np.ones(len(train)) if j==0 else np.clip((s[train]/max(T["p99"],1e-6))**min(9,2+j),.08,700.)
        G=np.zeros((K,K));rhs=np.zeros(K)
        for part in np.array_split(np.arange(len(train)),12):
            ii=train[part];dw=np.sqrt(w[ii]*boost[part]);a=(R[ii]*dw[:,None,None]).reshape(-1,K);b=(-base[ii]*dw[:,None]).ravel()
            G+=a.T@a;rhs+=a.T@b
        sc=np.maximum(np.sqrt(np.diag(G)),1e-6);G/=sc[:,None]*sc[None];G.flat[::K+1]+=cfg["ridge"]
        trial=np.linalg.solve(G,rhs/sc)/sc;co=trial if j==0 else .45*co+.55*trial
    return best,hist,train,hold
def ff(x):return F.from_float(float(x))
def aa(x):return arb(int(x.numerator))/int(x.denominator)
def ad(v,w):return sum(a*b for a,b in zip(v,w))
def ac(v,w):return [v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]]
def an(v):return ad(v,v).sqrt()
def exact_far_rate(x,n,ex,en,coef,C,R,A):
    # x,n are rational nominations with certified Euclidean errors, independent of any surface Hessian.
    x=list(map(aa,x));n=list(map(aa,n));old=an(n);n=[v/old for v in n];en=aa(en)+abs(old-1);ex=aa(ex)
    I=[[arb(int(i==j)) for j in range(3)] for i in range(3)]
    J=[[A[i][j]+coef[j+1][i] for j in range(3)] for i in range(3)]
    second=arb(0);k=4
    for i in range(3):
        for j in range(i,3):
            for d in range(3):J[d][i]+=coef[k][d]*x[j];J[d][j]+=coef[k][d]*x[i]
            second+=2*an(coef[k]);k+=1
    for c,m,r in zip(coef[10:],C,R):
        z=[x[i]-m[i] for i in range(3)];L=an(z);ru=L+ex;rl=L-ex
        if rl>=r:continue
        if not rl>0:rl=arb(0)
        q=1-ad(z,z)/(r*r);qp=1-(rl/r)**2
        if not qp>0:qp=qp.union(arb(0))
        second+=an(c)*(10*qp**4/r**2+80*qp**3*ru**2/r**4)
        if q<=0:continue
        if not q>0:q=q.union(arb(0))
        dg=-10*q**4/r**2
        for i in range(3):
            for j in range(3):J[i][j]+=c[i]*dg*z[j]
    S=[[J[i][j]+J[j][i] for j in range(3)] for i in range(3)]
    k=int(np.argmin([abs(float(y)) for y in n]));e=ac(n,I[k]);l=an(e);e=[a/l for a in e];f=ac(n,e)
    def q(u,v):return ad(u,[ad(row,v) for row in S])
    p=q(e,e);b=q(e,f);d=q(f,f);delta=((p-d)/2)**2+b*b
    if not delta>=0:delta=delta.nonnegative_part()
    v=abs((p+d)/2)+delta.sqrt();M=sum(sum(z*z for z in row) for row in S).sqrt()
    # Choose a rotation carrying the nominal unit normal to the true normal. Its distance to the identity is the normal distance.
    err=2*ex*second+2*en*M
    sc=10**7;lo=max(0,int(float((v-err).lower())*sc)-2);hi=int(float((v+err).upper())*sc)+3
    assert (lo==0 or v-err>=arb(lo)/sc) and v+err<=arb(hi)/sc
    return lo,hi
def main(cfg,out):
    tick=time.perf_counter();ctx.prec=130
    p=read("mesh.zip",cfg["mesh"],"complete-free-world-cap-and-true-native-circle-0.npz")
    hard=read("mesh.zip",cfg["mesh"],"whole-nine-phase-genuine-native-hard-rim-and-open-smooth-buffer.npz")
    fit=read("fit.zip",cfg["fit"],"whole-smooth-cap-hamiltonian-coefficients.npz")
    patches=read("patches.zip",cfg["patches"],"open-true-c4-sphere-patches-and-enclosed-hamiltonian-shear.npz")
    sites=read("continuous.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz")
    bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    W=hard["W"][0,0];m=Motion(W,fit["centers"],fit["radii"]);best,hist,tr,ho=solve(m,p,cfg);score,co,s,b=best;co=co.reshape(-1,3)
    v,J=m.values(p["V"],co);nv=dot(v,p["normal"]);field_norm=np.linalg.norm(v,axis=1)
    rigid_rows=np.column_stack([p["normal"],np.cross(p["V"],p["normal"])])
    wr=np.sqrt(p["area_weight"][tr]);omega=np.linalg.lstsq(wr[:,None]*rigid_rows[tr],wr*nv[tr],rcond=None)[0]
    rigid_residual=nv[ho]-rigid_rows[ho]@omega
    # Direct finite differences along independent true ambient directions.
    dirs=np.asarray([[.53,.24,.81],[-.35,.92,.13]]);dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    sel=np.unique(np.r_[ho[::max(1,len(ho)//18)],ho[np.argmax(s[ho])]])
    fd=[]
    for width in (2e-4,5e-5,1e-5):
        err=[]
        for d in dirs:
            vp,_=m.values(p["V"][sel]+width*d,co);vm,_=m.values(p["V"][sel]-width*d,co)
            err.append(float(abs((vp-vm)/(2*width)-J[sel]@d).max()))
        fd.append([width,max(err)])
    # Verify the hard-side collar derivative at all original material locations.
    vr,jr=m.values(W[:,0],co);rim=[float(abs(vr-W[:,2]).max()),float(abs(jr@W[:,1,:,None]-W[:,4,:,None]).max()),float(abs(jr@W[:,2,:,None]-W[:,5,:,None]).max())]
    coef=[[aa(ff(t)) for t in row] for row in co];C=[[aa(ff(t)) for t in row] for row in fit["centers"]];R=[aa(ff(t)) for t in fit["radii"]];am=[[aa(ff(t)) for t in row] for row in m.A]
    cert=[]
    for k in patches["certified_rate_row_lower_upper"][:,0]:
        k=int(k);j=int(patches["exact_free_index"][k]);n=[F(int(y),int(patches["normal_denominators"][k])) for y in patches["normal_numerators"][k]];x=[ff(y)+F(181,200)*z for y,z in zip(sites["exact_free"][j],n)]
        lo,hi=exact_far_rate(x,n,F(4,10**23),F(2,10**11),coef,C,R,am);cert.append([0,k,lo,hi])
    # Independently screen each other tested point against the complete TRUE rim, including the .001 radial return from P=4.
    Q=6553600;V=p["V"];Xq=np.rint(V*Q).astype(np.int64);enrim=bank["eX_N"][-1,:,0];rimq=(bank["X"][-1]*Q+50000000)//10**8
    pos=np.ceil((p["continuous_zero_distance_upper"]+4e-23)*Q).astype(np.int64)+3
    cost=int(np.ceil(enrim.max()*Q/1.e8))+int(np.ceil(Q*(.001+4*355/(113*1024))))+4
    subset=np.unique(np.r_[ho[np.argsort(-s[ho])[:128]],ho[::max(1,len(ho)//160)]])
    for i in subset:
        z=Xq[i]-rimq;ds=np.min(np.einsum("ij,ij->i",z,z));req=int(np.ceil(Q*.445))+pos[i]+cost
        if ds<=req*req:continue
        x=list(map(ff,V[i]));n=list(map(ff,p["normal"][i]))
        lo,hi=exact_far_rate(x,n,F(int(pos[i]),Q),ff(p["continuous_normal_error_upper"][i])+F(2,10**11),coef,C,R,am)
        cert.append([1,int(i),lo,hi])
    cert=np.asarray(cert,dtype=np.int64);audit=[]
    for k in (0,1):
        g=cert[cert[:,0]==k]
        if len(g):audit.append(dict(group=k,count=len(g),max_true_lower=float(g[:,2].max()/1e7),max_true_upper=float(g[:,3].max()/1e7),max_interval_width=float(np.max(g[:,3]-g[:,2])/1e7)))
    np.savez_compressed(out/"independent-three-component-physical-cap-velocity-and-directed-first-strains.npz",
      centers=fit["centers"],radii=fit["radii"],co=co,rigid_A=m.A,rigid_b=m.b,material_vertex_world=V,
      world_velocity=v,world_jacobian=J,nominal_peak=s,normal_velocity=nv,training=tr,held=ho,
      exact_far_certificates=cert,cert_scale=10**7,hard_rim_W=W,chosen=b)
    ret=dict(train=hist[b]["train"],held=hist[b]["independent"],baseline=hist[0],steps=hist,selected=b,cartesian_unknowns=co.size,
      actual_far_checks=audit,ambient_derivative_fd=fd,registered_boundary_velocity_ds_du_errors=rim,
      held_rms_normal_after_rigid_fit=float(np.sqrt(np.average(rigid_residual**2,weights=p["area_weight"][ho]))),rms_world_normal_velocity=float(np.sqrt(np.average(nv**2,weights=p["area_weight"]))),max_velocity=float(field_norm.max()),
      seconds=time.perf_counter()-tick,meaning="The inner full disk follows its analytic material generator. The whole registered cap uses three independent world velocity components. Only the listed far checks are directed on the fixed C4 surface. The full sampled tensor uses its stored position and normal representatives. No nominal shape operator enters. The result is first order at time zero.")
    (out/"summary.json").write_text(json.dumps(ret,indent=2));print("WHOLE_PHYSICAL_FIRST_VELOCITY",json.dumps({k:v for k,v in ret.items() if k!="steps"}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
