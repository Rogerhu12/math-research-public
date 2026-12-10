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
            row.update(focusing=tested,max_free_radius=max(mem['R0'][1:].max(),mem['R1'][1:].max()))
            f=out/f'new-physical-beta-meridians-{B}-{r}-{lower_height}.npz';np.savez_compressed(f,**mem,world=Y,J=data['J'],parameters=[e,mu,T,p,B],waist=data['waist'],rolling_radius=r,p_over_s=coef);row['member']=hashlib.sha256(f.read_bytes()).hexdigest()
        rows.append(row);print(json.dumps(row),flush=True);(out/'new-beta-meridian-pairs-and-sufficient-common-positive-curvature-tests.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
