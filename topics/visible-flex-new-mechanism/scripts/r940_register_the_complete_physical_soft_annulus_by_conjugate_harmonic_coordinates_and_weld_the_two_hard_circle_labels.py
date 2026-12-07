"""Compute the physical conjugate harmonic angle and weld both complete hard circles.

The two harmonic functions use complementary Dirichlet boundary arcs of one
mirror quarter of the true soft annulus. The reported triangle tests are
discrete; the continuum welding argument is given in the accompanying result.
"""
import json, sys
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial

cfg = json.loads(Path(sys.argv[1]).read_text())
output = Path(sys.argv[2]); output.mkdir(exist_ok=True, parents=True)
bank = Path(sys.argv[3])
# Reuse the original, registered mesh and stiffness verbatim.
text = Path(cfg["dtn_source"]).read_text()
shared = {"__name__":"harmonic_annulus_support"}
exec(compile(text[:text.index("reports=[evaluate")],cfg["dtn_source"],"exec"),shared)
archive = shared["archive"]; worlds = shared["world"]; norm = shared["normals"]
make_mesh = shared["make_mesh"]; harmonic_energy=shared["harmonic_energy"]
base = np.load(next(bank.rglob("positive-angular-area-chart-with-both-exact-hard-cores-and-the-complete-soft-mask.npz")))
nfull=worlds.shape[1]
slope_poly=Polynomial([1.,0.,-1.])**6
bump=[slope_poly.deriv(k) for k in range(4)]


class AngularTrace:
    def __init__(self, node, target):
        self.node=node.copy();self.target=target.copy()
        self.node[0]=0.;self.node[-1]=np.pi/2
        if np.any(np.diff(self.node)<=0):raise ValueError("the P1 harmonic boundary angle is not monotonically ordered")
        k=min(12,len(node)//3)
        self.freq=2.*np.arange(1,k+1)
        matrix=np.sin(self.node[:,None]*self.freq)
        self.coef=np.linalg.lstsq(matrix,self.target-self.node,rcond=None)[0]
        self.error=self.target-self.node-matrix@self.coef;self.error[[0,-1]]=0
        d=np.diff(self.node)
        self.rad=.47*np.r_[d[0],np.minimum(d[1:],d[:-1]),d[-1]]
        test=np.linspace(0,np.pi/2,32769)
        # Local bump supports are disjoint. Absolute polynomial coefficient
        # sums bound its second and third derivatives on the unit interval.
        bound2=np.dot(np.abs(self.coef),self.freq**2)+max(np.abs(self.error)/self.rad**2)*sum(abs(bump[2].coef))
        self.min_derivative=self.value(test,1).min()-bound2*(test[1]-test[0])
        for size in [131073,524289,1048577]:
            if self.min_derivative>0:break
            test=np.linspace(0,np.pi/2,size)
            self.min_derivative=self.value(test,1).min()-bound2*(test[1]-test[0])
        self.max_third=np.dot(np.abs(self.coef),self.freq**3)+max(np.abs(self.error)/self.rad**3)*sum(abs(bump[3].coef))
        if self.min_derivative<=0:raise ValueError(("boundary interpolation derivative",self.min_derivative))
    def value(self, x, k=0):
        x=np.asarray(x);flat=x.ravel();v=flat.copy() if k==0 else (np.ones_like(flat) if k==1 else np.zeros_like(flat))
        for f,c in zip(self.freq,self.coef):v+=c*f**k*np.sin(f*flat+k*np.pi/2)
        j=np.clip(np.searchsorted(self.node,flat),1,len(self.node)-1)
        j-=abs(flat-self.node[j-1])<abs(flat-self.node[j])
        u=(flat-self.node[j])/self.rad[j];hit=abs(u)<1
        v[hit]+=self.error[j[hit]]*bump[k](u[hit])/self.rad[j[hit]]**k
        return v.reshape(x.shape)
    def inverse(self, t):
        x=np.interp(t,self.target,self.node)
        for _ in range(5):x=np.clip(x-(self.value(x)-t)/self.value(x,1),0,np.pi/2)
        return x


def smooth(z):
    z=np.clip(z,0,1);return z**3*(10+z*(-15+6*z))
def deriv(z):
    z=np.clip(z,0,1);return 30*z*z*(1-z)**2
def collar(t,d):
    z=np.clip(t/d,0,1)
    return 1-smooth(z), d*(z-2.5*z**4+3*z**5-z**6)
def qvals(t,p):
    return np.stack([np.cos(p)/np.cosh(t),np.tanh(t),np.sin(p)/np.cosh(t)],axis=-1)


def weld(t,p,ell,traces,eta0):
    z=t/ell
    blend=smooth(z);db=deriv(z)/ell
    b0,b1=traces
    vals=[s.value(p) for s in traces];slopes=[s.value(p,1) for s in traces]
    angle=(1-blend)*vals[0]+blend*vals[1]
    av=db*(vals[1]-vals[0]);ap=(1-blend)*slopes[0]+blend*slopes[1]
    for i in range(2):
        v=t if i==0 else ell-t;sgn=1 if i==0 else -1
        width=min(.15*ell,np.sqrt(.3*min(b0.min_derivative,b1.min_derivative)/max(traces[i].max_third,1.)))
        q,integ=collar(v,width)
        f=-.5*v*v*q;df=-v*q+.5*v*v*deriv(v/width)/width
        angle+=f*traces[i].value(p,2)
        av+=sgn*df*traces[i].value(p,2)
        ap+=f*traces[i].value(p,3)
    width=.17*ell
    w0,I0=collar(t,width);w1,i1r=collar(ell-t,width);I1=width/2-i1r
    bb=[];bbp=[]
    for m in traces:
        x=m.inverse(angle);v=m.value(x,1)
        bb.append(v);bbp.append(m.value(x,2)/v)
    c=(ell-.5*width*(bb[0]+bb[1]))/(ell-width)
    cp=-.5*width*(bbp[0]+bbp[1])/(ell-width)
    Z=eta0+c*(t-I0-I1)+bb[0]*I0+bb[1]*I1
    zt=c*(1-w0-w1)+bb[0]*w0+bb[1]*w1
    za=cp*(t-I0-I1)+bbp[0]*I0+bbp[1]*I1
    return Z,angle,zt+za*av,za*ap,av,ap,zt*ap


def physical_metric(x,faces,potential,grad,q,t,upper_lam=None):
    local=potential[faces]
    gradients=(grad[:,1,None,:]*(local[:,1]-local[:,0])[:,:,None]+
               grad[:,2,None,:]*(local[:,2]-local[:,0])[:,:,None])
    gram=gradients@gradients.swapaxes(1,2)
    eigen=np.linalg.eigvalsh(gram)
    mask=eigen[:,0]>1.e-26
    et=t[faces].mean(axis=1)
    lo=np.log(np.maximum(eigen[:,0],1.e-30));hi=np.log(np.maximum(eigen[:,1],1.e-30))
    bins=np.linspace(et.min()-1.e-12,et.max()+1.e-12,65)
    bid=np.clip(np.digitize(et,bins)-1,0,63)
    table=[]
    for i in range(64):
        v=bid==i
        if not v.any():continue
        table.append([(bins[i]+bins[i+1])/2,lo[v].min(),hi[v].max(),(.5*(lo[v]+hi[v])).mean()])
    table=np.array(table)
    return dict(min_eigen=float(eigen.min()),max_eigen=float(eigen.max()),
                invalid_metric=int((~mask).sum()),max_log_anisotropy=float((hi-lo).max()),
                binned_minimax_maxlog=float((.5*(table[:,2]-table[:,1])).max())),table


def run(stride):
    rows,cols,x,normal,faces,boundary,bval=make_mesh(stride)
    data=np.load(next(bank.rglob(f"whole-harmonic-soft-annulus-dtn-and-shape-action-{stride}.npz")))
    assert np.array_equal(data["source_rows"],rows) and np.array_equal(data["source_angular_ids"],cols)
    U=data["radial_harmonic_coordinate"];nr,nc=len(rows),len(cols)
    ell=2*np.pi/data["full_energy"][6,6]
    ids=np.arange(nr*nc).reshape(nr,nc)
    side=np.r_[ids[:,0],ids[:,-1]]
    vals=np.r_[np.zeros(nr),np.full(nr,np.pi/2)][:,None]
    Phi,en,grads,area,grad,reac,res=harmonic_energy(x,faces,side,vals)
    p=Phi[:,0]
    theta=2*np.pi*cols/nfull
    bb=[AngularTrace(p.reshape(nr,nc)[i],theta) for i in [0,-1]]
    eta0=base["t_upper"][rows[0]]
    tau=ell*U
    Z,A,zt,zp,at,ap,det=weld(tau,p,ell,bb,eta0)
    raw=qvals(eta0+tau,p);new=qvals(Z,A)
    rr,traw=physical_metric(x,faces,np.c_[tau,p],grad,raw,tau)
    rc,tcor=physical_metric(x,faces,np.c_[Z,A],grad,new,Z)
    def orientation(qq):
        v=qq[faces];d=np.einsum("ij,ij->i",np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),v.sum(axis=1))
        sg=np.sign(np.median(d));return int((sg*d<=0).sum()),float((sg*d).min())
    ro=orientation(raw);co=orientation(new)
    residual_edges=max(abs(A.reshape(nr,nc)[0]-theta).max(),abs(A.reshape(nr,nc)[-1]-theta).max())
    trace_der=np.array([m.min_derivative for m in bb])
    report=dict(stride=stride,nverts=len(x),ell=float(ell),eta_start=float(eta0),raw=rr,corrected=rc,
                raw_spatial_sphere_flips=ro[0],corrected_spatial_sphere_flips=co[0],
                raw_min_orient=ro[1],corrected_min_orient=co[1],registered_boundary_angle_error=float(residual_edges),
                harmonic_conjugate_free_res=float(res),weld_min_jacobian=float(det.min()),
                boundary_derivative_lower=trace_der.tolist(),harmonic_boundary_min_step=float(min(np.diff(bb[0].node).min(),np.diff(bb[1].node).min())),
                phase_twojet_width=[min(.15*ell,np.sqrt(.3*min(trace_der)/max(b.max_third,1.))) for b in bb])
    if stride==1:
        qfull=base["Q_vertex"].copy();nw=(len(qfull)-2)//nfull;mid=(nw-1)//2
        qworld=qfull[:-2].reshape(nw,nfull,3)
        angles=2*np.pi*np.arange(nfull)/nfull
        signs=np.c_[np.where(np.cos(angles)>=0,1.,-1.),np.ones(nfull),np.where(np.sin(angles)>=0,1.,-1.)]
        j=np.arange(nfull)%(nfull//2);jj=np.minimum(j,nfull//2-j)
        qworld[mid+rows]=new.reshape(nr,nc,3)[:,jj]*signs
        new_mod=float(base["modulus_c"])*np.exp(eta0+ell-base["t_upper"][rows[-1]])
        top=np.asarray(base["upper_xi_row_ids"]);xi=base["pole_stereographic_xi_1_and_2_six_upper_rows"][:,:,0,:]
        den=new_mod**2+(xi**2).sum(axis=2)
        qworld[mid+top,:,0]=2*new_mod*xi[:,:,0]/den
        qworld[mid+top,:,1]=2*new_mod**2/den-1
        qworld[mid+top,:,2]=2*new_mod*xi[:,:,1]/den
        qworld[:mid]=qworld[:mid:-1]*[1,-1,1]
        fn=archive["F"];tri=qfull[fn]
        d=np.einsum("ij,ij->i",np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),tri.sum(axis=1))
        oriented=np.sign(np.median(d))*d
        report.update(modulus_c=new_mod,complete_triangles=len(fn),complete_flips=int((oriented<=0).sum()),complete_orientation_min=float(oriented.min()),
                      full_sphere_error=float(np.max(abs((qfull*qfull).sum(axis=1)-1))))
        np.savez_compressed(output/"complete-physical-harmonic-two-boundary-welded-sphere-vertices.npz",Q_vertex=qfull,material_s=archive["material_s"],
                            source_rows=rows,source_angular_ids=cols,raw_harmonic_quarter=np.c_[tau,p],
                            welded_harmonic_quarter=np.c_[Z,A],local_weld_jacobian=np.stack([zt,zp,at,ap],axis=-1),
                            raw_per_level_eigen_table=traw,welded_per_level_eigen_table=tcor,report=json.dumps(report))
    (output/f"harmonic-welding-resolution-{stride}.json").write_text(json.dumps(report,indent=2)+"\\n")
    print("physical harmonic two-boundary welding",json.dumps(report),flush=True)
    return report

reports=[run(s) for s in cfg["strides"]]
(output/"complete-harmonic-welding-summary.json").write_text(json.dumps(reports,indent=2)+"\n")
