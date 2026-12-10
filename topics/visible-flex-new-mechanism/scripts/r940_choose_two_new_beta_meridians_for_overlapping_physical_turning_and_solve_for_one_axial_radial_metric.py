"""Minimize the common radius upper envelope of each real arc instead of minimizing cap height. Solve a sufficient piecewise positive Jacobi curvature problem on their physical arclengths."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_solve_continuous_forward_supports_for_all_resolved_beta_meridians_and_exchange_the_reverse_support_directions import solve,axis_data,dth
def arc(q,R,angle,ss):
    # Exact antiderivative of the quintic step interpolating the two endpoint radii.
    gap=np.diff(q);L=np.r_[0,np.cumsum(.5*gap*(R[:-1]+R[1:])*angle)];goal=(1-ss)*L[-1];j=np.clip(np.searchsorted(L,goal,side='right')-1,0,len(q)-2)
    lo=np.zeros(len(j));hi=np.ones(len(j));a=R[j];b=R[j+1]-a
    for _ in range(45):
        t=(lo+hi)/2;v=L[j]+gap[j]*angle*(a*t+b*t**4*(2.5-3*t+t*t));left=v>goal;hi=np.where(left,t,hi);lo=np.where(left,lo,t)
    t=(lo+hi)/2;Rvals=a+b*t**3*(10-15*t+6*t*t);f=q[j]+gap[j]*t
    rr=[]
    for i in range(len(f)-1):
        inner=R[(q>=f[i+1])&(q<=f[i])];rr.append(max(Rvals[i],Rvals[i+1],max(inner,default=0)))
    return angle*(1-f),np.array(rr),L[-1]
def positive(q,rs,theta,parentJ,r,n):
    Jend,Pend=parentJ;u=np.arange(n+1)/n;A=[arc(q,R,t,u) for R,t in zip(rs,theta)]
    L=np.mean([a[2] for a in A]);z=L*u;den=np.maximum(A[0][1],A[1][1]);turn=np.minimum(np.diff(A[0][0]),np.diff(A[1][0]));a=np.diff(z**2)/2;b=np.diff(z**3)/3
    # p(s)=c_j*s; J(s)/s decreases so only each right edge is needed.
    C=np.eye(n)*r;cap=1/den
    for j in range(n):C[j,:j+1]+=cap[j]*(a[:j+1]-b[:j+1]/z[j+1])
    E=np.array([a,L*a-b]);d=[1-Pend,L-Jend]
    # Separate maximal strictly positive slack from a merely closed feasible cone.
    res=linprog(np.r_[np.zeros(n),-1.],A_ub=np.r_[np.c_[C,np.ones(n)],np.c_[-np.eye(n),np.ones(n)]],b_ub=np.r_[cap,np.zeros(n)],A_eq=np.c_[E,np.zeros(2)],b_eq=d,bounds=[(0,None)]*n+[(None,None)],method='highs')
    xx=np.clip(L/2,z[:-1],z[1:]);out=dict(bins=n,L=L,turn=turn.sum(),relaxed_scalar_radius=np.sum(turn*xx*(L-xx))/(L-Jend),constructive_margin=res.x[-1] if res.success else None)
    if res.success:out['minimum_c']=res.x[:-1].min()
    return out,(res.x[:-1].copy() if res.success else np.array([]))
def smooth_profile(q,rs,theta,parentJ,r,n):
    # Normalized material arclength. Every node-to-node interpolant is a convex smoothstep.
    u=np.unique(np.r_[np.linspace(0,1,n+1),.0001,.001,.999,.9999])
    arcs=[arc(q,R,t,u) for R,t in zip(rs,theta)];L=arcs[0][2];assert abs(arcs[1][2]-L)<1e-10
    z=L*u;nc=len(z);v,t=np.polynomial.legendre.leggauss(8);v=(v+1)/2;t=t/2
    w=v**3*(10-15*v+6*v*v);off=np.diff(z);s=z[:-1,None]+off[:,None]*v
    mass=np.zeros((nc-1,nc));mom=mass.copy()
    for i in range(nc-1):
        for k,b in enumerate([1-w,w]):
            mass[i,i+k]=off[i]*np.sum(t*s[i]*b);mom[i,i+k]=off[i]*np.sum(t*s[i]**2*b)
    J,P=parentJ;K0=1/(rs[0][-1]*rs[1][-1]);last=.025*J/L
    C=[];rhs=[];A=np.cumsum(mass,axis=0);B=np.cumsum(mom,axis=0)
    cap=1/np.maximum(arcs[0][1],arcs[1][1])
    for i in range(nc-1):
        for j in [i,i+1]:
            row=cap[i]*(A[i]-B[i]/z[i+1]);row[j]+=r
            C.append(np.r_[row,1.]);rhs.append(cap[i])
    E=np.stack([A[-1],L*A[-1]-B[-1],np.eye(nc)[0],np.eye(nc)[-1]])
    rows=np.vstack([C,np.c_[-np.eye(nc),np.ones(nc)]])
    res=linprog(np.r_[np.zeros(nc),-1.],A_ub=rows,b_ub=np.r_[rhs,np.zeros(nc)],A_eq=np.c_[E,np.zeros(4)],b_eq=[1-P,L-J,K0,last],bounds=[(0,None)]*nc+[(None,None)],method='highs')
    ans=dict(success=res.success,Kpole=K0,rim_p_over_s=last,length=L)
    if not res.success:return ans,{}
    c=res.x[:-1];j=z[1:]-(z[1:,None]*A-B)@c;der=1-A@c
    ans.update(slack=res.x[-1],minimum_c=c.min(),Jrim=j[-1],Jprime_rim=der[-1],J_over_s_min=(j/z[1:]).min(),curvature_inequality_min=(cap*j/z[1:]-r*np.maximum(c[:-1],c[1:])).min())
    return ans,dict(s_axis=z,p_over_s_smooth=c,Jnodes=np.r_[0.,j],Jprime_nodes=np.r_[1.,der])
def main():
    c=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    fs={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};data=np.load(fs[c['source']]);Y=data['world'];F=Y[:,2:5];V=Y[:,8:11];N=np.cross(dth(F),V);N/=np.linalg.norm(N,axis=1)[:,None];e,mu,T,p,_=data['parameters']
    ds=[axis_data(Y,0,0,[e,mu,np.sqrt(1+.025/mu)]),axis_data(Y,len(Y)//4,1,[e,mu,np.sqrt(1+.025/mu)])];theta=[np.pi/2+d['beta'] for d in ds];rows=[]
    for B,r,lower_height in c['windows']:
        fit,mem=solve(F,N,ds,r,B,c['margin'],head=lower_height);row=dict(B=B,rolling=r,lower_height=lower_height,fit=fit)
        if mem:
            tested=[];coef=None
            for n in c['bins']:
                obj,coef=positive(mem['q'],[mem['R0'],mem['R1']],theta,c['boundary'],B/5,n);tested.append(obj)
            sm,profile=smooth_profile(mem['q'],[mem['R0'],mem['R1']],theta,c['boundary'],B/5,128);row['smooth_common_metric']=sm
            row.update(focusing=tested,max_free_radius=max(mem['R0'][1:].max(),mem['R1'][1:].max()))
            f=out/f'new-physical-beta-meridians-{B}-{r}-{lower_height}.npz';np.savez_compressed(f,**mem,world=Y,J=data['J'],parameters=[e,mu,T,p,B],waist=data['waist'],rolling_radius=r,p_over_s=coef,**profile);row['member']=hashlib.sha256(f.read_bytes()).hexdigest()
        rows.append(row);print(json.dumps(row),flush=True);(out/'new-beta-meridian-pairs-and-sufficient-common-positive-curvature-tests.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
