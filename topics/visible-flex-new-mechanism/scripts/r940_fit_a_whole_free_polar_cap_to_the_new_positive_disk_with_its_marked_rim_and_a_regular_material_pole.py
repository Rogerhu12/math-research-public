"""A single disk chart fills the complete complementary cap, with no lower receiver."""
from pathlib import Path
import json
import math
import sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.optimize import least_squares

RADIUS=.2913704626261291
TIME=np.array([0.,np.pi/8,np.pi/4])
I5=np.eye(5)
def records(folder):
    return np.load(next(Path(folder).rglob("new-donor-with-real-weak-flight-clearance.npz")))

def grid(nr,nu):
    r=np.linspace(.0005,1.,nr)
    r=np.unique(np.r_[r,.92,.966,.988,.997])
    u=2*np.pi*np.arange(nu)/nu
    return np.repeat(r,nu),np.tile(u,len(r))

def profile(powers,coeff,r):
    v=np.zeros((len(r),3),complex)
    for degree,c in zip(powers,coeff):
        for j in range(3):
            f=(1,degree,degree*(degree-1))[j]
            if f:v[:,j]+=c*f*r**(degree-j)
    return v

def polar_jet(n,v,r,u):
    a,b,c=v.T;ex=np.exp(1j*n*u)
    return ex[:,None]*np.stack([a,b,1j*n*a/r,c,1j*n*(b/r-a/r**2),b/r-n*n*a/r**2],axis=1)

def end_lift(data,r,u,L,accel,height):
    # Cap r increases from its regular pole to the upper rim. Along the
    # outgoing donor meridian ds/dr=-L, d2s/dr2=accel at that rim.
    rim=data['six'][-1]
    tr=np.stack([rim[:,0],-L*rim[:,1],L*L*rim[:,3]+accel*rim[:,1]])
    cf=np.fft.rfft(tr,axis=1)/len(rim)
    X=np.zeros((len(r),6,3))
    for n in range(cf.shape[1]):
        f,g,h=cf[:,n]
        b=(n*f-g)/2
        c=(h-n*(n-1)*f+(4*n+2)*b)/8
        coeff=np.array([f+b+c,-b-2*c,c])
        for j in range(3):
            p=profile([n,n+2,n+4],coeff[:,j],r)
            X[:,:,j]+=(1 if n==0 or n==len(rim)//2 else 2)*polar_jet(n,p,r,u).real
    v=profile([0,2,4,6],[1.,-3.,3.,-1.],r)
    X[:,:,2]+=height*polar_jet(0,v,r,u).real
    return X

def bases(r,u):
    fields=[]
    for m in range(5):
        for j in range(3):
            p=profile([m+2*j+i for i in (0,2,4,6)],[1.,-3.,3.,-1.],r)
            jet=polar_jet(m,p,r,u)
            fields.append(jet.real)
            if m:fields.append(jet.imag)
    return np.stack(fields,axis=-1)

def geometry(x):
    A,B=x[:,1],x[:,2]
    raw=np.cross(A,B);area=np.linalg.norm(raw,axis=1)
    N=raw/np.maximum(area[:,None],1e-12)
    E=np.einsum("ij,ij->i",A,A);F=np.einsum("ij,ij->i",A,B);G=np.einsum("ij,ij->i",B,B)
    p,q,s=np.einsum("nki,ni->kn",x[:,3:],N)
    det=np.maximum(area**2,1e-16);tr=(p*G-2*q*F+s*E)/det
    kval=(p*s-q*q)/det
    root=np.sqrt(np.maximum(.25*tr**2-kval,0.))
    return N,area,np.stack([E,F,G],axis=-1),np.stack([tr/2-root,tr/2+root],axis=-1)

def local(x,metric):
    n,area,g,k=geometry(x)
    # The inverse square root uses a true per-material SPD reference.
    E,F,G=metric.T
    det=np.maximum(E*G-F*F,1e-8)
    d=(g-metric)
    a=d[:,0]/E
    b=(d[:,1]-d[:,0]*F/E)/np.sqrt(det)
    c=(E*d[:,2]-2*F*d[:,1]+F**2/E*d[:,0])/det
    # Smoothly saturated shape rows keep a folded seed numerically finite.
    v=np.maximum(abs(k)*RADIUS-.97,0.)
    curvature=np.sign(k)*np.log1p(v)
    return np.column_stack([a,np.sqrt(2)*b,c,curvature,np.maximum(.15-area,0.)])

def pair_data(X,N,select):
    p=X[select,0];n=N[select]
    a=p+RADIUS*n;b=p-RADIUS*n
    ds,ids=cKDTree(b).query(a,k=2)
    j=ids[:,0]
    return np.maximum(2*RADIUS-ds[:,0],0.)/RADIUS,select[j]

def diameter(c):
    h=np.unique(np.rint(np.linspace(0,len(c)-1,min(600,len(c)))).astype(int))
    d=cdist(c[h],c).max(axis=0);j=np.argmax(d)
    return np.linalg.norm(c-c[j],axis=1).max()+2*RADIUS

def evaluate(data,xx,full,metric=None):
    N,area,g,k=geometry(xx)
    upper=data['six'][::4,::4,0].reshape(-1,3)
    un=-data['normal'][::4,::4].reshape(-1,3)
    x=np.r_[xx[:,0],upper];n=np.r_[N,un];plus=x+RADIUS*n;minus=x-RADIUS*n
    ds,kj=cKDTree(minus).query(plus);ix=int(np.argmin(ds))
    return dict(curvature_max=float(abs(k).max()),curvature_q99=float(np.quantile(abs(k),.99)),
       area_min=float(area.min()),ball_distance_margin=float(ds[ix]-2*RADIUS),
       opposite_witness=[ix,int(kj[ix])],initial_ball_diameter_lower=float(diameter(minus)),
       shape_area_sum=float(area.mean()),max_gram_row=float(abs(local(xx,metric)[:,:3]).max()) if metric is not None else None)

def localized_jac(X,Q,metric):
    base=local(X,metric);a=np.empty((len(X),base.shape[1],5,3))
    for j in range(5):
        for k in range(3):
            X[:,j+1,k]+=1e-6;y=local(X,metric)
            X[:,j+1,k]-=2e-6;z=local(X,metric)
            X[:,j+1,k]+=1e-6
            a[:,:,j,k]=(y-z)/2e-6
    return np.einsum("nljc,njb->nlbc",a,Q[:,1:,:]).reshape(len(X),base.shape[1],-1)

def main(inp,out):
    data=records(inp);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    r,u=grid(11,32);r2,u2=grid(33,96)
    Q=bases(r,u);nq=Q.shape[-1];Qh=bases(r2,u2)
    # All seeds share the same top disk. Rank by full-cap shape, area,
    # two-sided centers and actual initial inball diameter.
    cand=[]
    for L in (.5,1.,1.5,2.1):
        lift=end_lift(data,r,u,L,0.,0.)
        for acc in (-2.,0.,2.):
            if acc!=0:lift=end_lift(data,r,u,L,acc,0.)
            else:lift=end_lift(data,r,u,L,0.,0.)
            for z in (-.9,-.3,.3,.9,1.5):
                x=lift.copy();x[:,:,2]+=Q[:,:,0]*z
                e=evaluate(data,x,False)
                score=e["curvature_q99"]*RADIUS+.09*np.log1p(e["curvature_max"])+7*max(0.,-e["ball_distance_margin"])+2*max(0.,e["initial_ball_diameter_lower"]-10*RADIUS)
                cand.append((float(score),L,acc,z,e))
    cand.sort(key=lambda z:z[0]);_,L,acc,height,_=cand[0]
    shifts=list(TIME);base=np.array([end_lift(data,r,u+t,L,acc,height) for t in shifts])
    held=np.array([end_lift(data,r2,u2+t,L,acc,height) for t in shifts])
    cf=np.zeros((len(shifts),nq,3))
    g0=np.array([geometry(z)[2] for z in base])
    reference=g0.mean(axis=0)
    # A regular constant adds scale only to the residual preconditioner.
    reference[:,0]+=.08;reference[:,2]+=.08
    hard=data['six'][::8,::8,0].reshape(-1,3)
    hardN=-data['normal'][::8,::8].reshape(-1,3)
    idx=np.arange(0,len(r),2)
    def build(x):
        return base+np.einsum("njb,tbc->tnjc",Q,x.reshape(cf.shape))
    def residual(x,jac=False):
        xx=build(x);nn=len(xx);z=np.array([local(y,reference) for y in xx]);z[:,:,:3]-=z[:,:,:3].mean(axis=0)
        wt=np.array([1.,1.,1.,.85,.85,4.]);loc=(z*wt).ravel();par=x.reshape(nn,-1);sz=par.shape[1]
        plusrows=[];jp=[]
        # Center derivatives are local in the material first jet. Recompute
        # after every step; contacts may switch.
        for ti,Y in enumerate(xx):
            normals,area,_,_=geometry(Y)
            P=np.r_[Y[idx,0],hard];N=np.r_[normals[idx],hardN]
            V=P+RADIUS*N;B=P-RADIUS*N;dis,ids=cKDTree(B).query(V)
            violated=dis<2*RADIUS-1e-9
            v=np.maximum(0.,2*RADIUS-dis)*8/RADIUS
            plusrows.append(v)
            if jac:
                A=Y[idx,1];C=Y[idx,2];ng=normals[idx]
                proj=np.eye(3)-np.einsum('ni,nj->nij',ng,ng)
                dn=[]
                for axis in np.eye(3):
                    d1=np.cross(axis,C)[:,None,:]*Q[idx,1,:,None]
                    d2=np.cross(A,axis)[:,None,:]*Q[idx,2,:,None]
                    dn.append(np.einsum('nij,nbj->nbi',proj,d1+d2)/np.maximum(area[idx,None,None],1e-12))
                dn=np.stack(dn,axis=2).reshape(len(idx),sz,3)
                dx=(Q[idx,0,:,None,None]*np.eye(3)[None,None]).reshape(len(idx),sz,3)
                dplus=np.pad(dx+RADIUS*dn,((0,len(hard)),(0,0),(0,0)))
                dminus=np.pad(dx-RADIUS*dn,((0,len(hard)),(0,0),(0,0)))
                unit=(V-B[ids])/np.maximum(dis[:,None],1e-9)
                md=-8/RADIUS*np.einsum('ni,nbi->nb',unit,dplus-dminus[ids])
                md[~violated]=0
                block=np.zeros((len(P),nn*sz));block[:,ti*sz:(ti+1)*sz]=md;jp.append(block)
        if not jac:return np.r_[loc,*plusrows,.004*x]
        raw=np.array([localized_jac(Y.copy(),Q,reference) for Y in xx])
        npt=len(r);J=np.zeros((nn,npt,6,nn,sz))
        for t in range(nn):
            J[t,:,:,t]+=raw[t]
            for j in range(nn):J[t,:,:3,j]-=raw[j,:,:3]/nn
        return np.vstack([(J*wt[None,None,:,None,None]).reshape(loc.size,-1),*jp,.004*np.eye(len(x))])
    x0=cf.ravel();f0=residual(x0);J0=residual(x0,True)
    direction=np.cos(np.arange(len(x0))+1.3);h=1.e-6
    # Contact equality on the diagonal is nonsmooth but identically zero.
    fd=(residual(x0+h*direction)-residual(x0-h*direction))/(2*h)
    jerr=float(np.linalg.norm(fd-J0@direction)/max(1.,np.linalg.norm(fd)))
    opt=least_squares(residual,x0,jac=lambda x:residual(x,True),max_nfev=24,
        method='trf',x_scale='jac',tr_solver='lsmr',tr_options={'maxiter':140},ftol=2e-10)
    fitted=opt.x.reshape(cf.shape);yh=held+np.einsum('njb,tbc->tnjc',Qh,fitted)
    gh=np.array([geometry(y)[2] for y in yh]);mean=gh.mean(axis=0)
    report=dict(first_six_seeds=cand[:6],phase=list(shifts),actual_metric_max=[float(abs(local(y,mean)[:,:3]).max()) for y in yh],
        curvature_and_ball=[evaluate(data,y,True,mean) for y in yh],derivative_relative_error=jerr,
        evaluations=opt.nfev,initial_l2=float(f0@f0),end_l2=float(2*opt.cost),
        parameter_count=len(opt.x),training_radii=len(np.unique(r)),training_angles=32,
        held_radii=len(np.unique(r2)),held_angles=96,chosen_L=L,chosen_acc=acc,chosen_height=height)
    print("WHOLE_CAP",json.dumps(report),flush=True)
    (out/'complete-cap-summary.json').write_text(json.dumps(report,indent=2))
    np.savez_compressed(out/'all-three-entire-cap-states.npz',material_radius=r2,material_angle=u2,
        physical_polar_jets=yh,induced_metric=gh,mean_metric=mean,coefficients=fitted,
        independent_rim=data['six'][-1],phase=TIME,seed_parameters=[L,acc,height])
if __name__=="__main__":main(*sys.argv[1:])
