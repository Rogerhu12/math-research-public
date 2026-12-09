"""Boundary moments versus every permitted mean curvature sign on each positive-curvature part of the actual disk."""
from pathlib import Path
import numpy as np,json,time,itertools
from scipy.optimize import linprog
from scipy.interpolate import PchipInterpolator
from scipy.sparse import csr_matrix
from r940_solve_the_complete_regular_cartesian_codazzi_gauss_system_with_a_free_radial_conformal_metric_and_the_actual_full_spatial_rim import radials,metric,prepare,edge,rim
OUT="actual-complete-cap-boundary-codazzi-moment-cross-sections-of-the-old-and-released-metrics"
def check(raw,clock,K,H,h,S,z,ng=64,na=50,nmax=26):
    u=np.arange(4096)*2*np.pi/4096;_,_,m,q=rim(u,raw,clock,K)
    f=np.fft.fft(m-q)/len(u);modes=np.arange(0,nmax+1,2);b=f[modes].real
    tx,r,U,K0=metric(H,h,S,clock,K,4001);I=PchipInterpolator(tx,np.log(U));Ic=PchipInterpolator(tx,K0)
    x=(np.arange(ng)+.5)/ng;theta=(np.arange(na)+.5)*np.pi/(2*na)
    rfun=radials(x*x,len(z));corr=rfun[:,0]@z
    lx=I.derivative()(x)+2*x*(rfun[:,1]@z);warp=np.exp(I(x)+corr);C=x*warp
    k=np.exp(-2*corr)*(Ic(x)-(rfun[:,2]@z)*np.exp(-2*I(x)))
    R=1.01;B=(1/R+R*k)/2;pos=k>0
    if min(B)<0 or max(k)>1/R**2:return dict(curvature_ineligible=[float(k.min()),float(k.max())])
    sg=np.zeros(ng,int);count=0
    for i in range(ng):
        if pos[i] and (i==0 or not pos[i-1]):count+=1
        if pos[i]:sg[i]=count
    if count>10:raise ValueError(("unexpected positive components",count))
    X=2*(C[None,:]/clock.radius)**2*x[None,:]**(modes[:,None]-1)*(modes[:,None]+1+x*lx)/ng
    A=(X[:,:,None]*np.cos(modes[:,None]*theta)[:,None,:]/na).reshape(len(modes),-1)
    N=ng*na;res=[];ws=[]
    for role in itertools.product((-1,1),repeat=count):
        lo=-B.copy();hi=B.copy()
        for i,sign in enumerate(role,1):
            ix=sg==i
            if sign==1:lo[ix]=np.sqrt(k[ix])
            else:hi[ix]=-np.sqrt(k[ix])
        L=np.repeat(lo,na);U=np.repeat(hi,na);center=(L+U)/2;rad=(U-L)/2
        target=b-A@center
        # Maximizing the dual separation over a unit l1 ball is equivalent to projection of this zonotope.
        def cost(y):
            return float(target@y-np.dot(rad,abs(y@A)))
        def row(y):
            return target-A@(rad*np.sign(y@A))
        rows=[target.copy()]+[row(y) for y in np.r_[np.eye(len(b)),-np.eye(len(b))]]
        best=0.;dual=np.zeros(len(b));upper=np.inf
        for iteration in range(650):
            R0=np.array(rows);M=len(b)
            mat=np.vstack((np.c_[-R0,R0,np.ones(len(R0))],np.r_[np.ones(2*M),0.]))
            ans=linprog(np.r_[np.zeros(2*M),-1.],A_ub=mat,b_ub=np.r_[np.zeros(len(R0)),1.],
              bounds=[(0,1)]*(2*M)+[(0,None)],method="highs-ds")
            if not ans.success:break
            y=ans.x[:M]-ans.x[M:2*M];val=cost(y);upper=ans.x[-1]
            if val>best:best,dual=val,y.copy()
            if upper-best<2e-8:break
            rows.append(row(y))
        res.append(dict(signs=list(role),residual=best,dual=best,upper=upper,norm=float(sum(abs(dual))),iterations=iteration+1,LP=ans.message))
        ws.append(dual)
    wr=np.argmin([v["residual"] for v in res])
    return dict(radial=ng,angular=na,highest=nmax,positive_ranges=[[float(x[sg==i].min()),float(x[sg==i].max())] for i in range(1,count+1)],data=b.tolist(),finite_required_margin=float(res[wr]["residual"]),rows=res,dual_directions=np.array(ws).tolist())
def run():
    st=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();C=edge.actual_rim()
    [f]=Path("previous-free-disk").rglob("*.npz")
    with np.load(f) as z:v=z["accepted_state"][-11:]
    result={}
    for which,control in (("original",np.zeros_like(v)),("released",v)):
        result[which]=[check(C,clk,float(K),H,h,w.S,control,*n) for n in ((52,40,22),(95,64,38))]
        print("ACTUAL COMPLETE CAP MEAN CURVATURE MOMENTS",which,[(a.get("finite_required_margin"),a.get("positive_ranges")) for a in result[which]],flush=True)
        Path(OUT+".json").write_text(json.dumps(dict(results=result,elapsed=time.perf_counter()-st),separators=(",",":"),allow_nan=False))
    print("COMPLETE CAP TWO TARGETS AND ALL POSITIVE SIGN COMPONENTS",json.dumps(result,separators=(",",":")),flush=True)
if __name__=="__main__":run()
