"""Integrate projected increments about the exact analytic/circular waist and reconstruct one radial-Hermite, angular-Fourier position. A supported product restores the actual swept rotation exactly."""
import sys,json,hashlib
from pathlib import Path
from math import comb
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta,roots_legendre
from r940_reconstruct_the_genuine_swept_beta_belt_by_integrating_the_angular_frame_and_differentiating_the_same_position import der,proj,integral,evaluate,rho_at,diagnostics
def theta_data(t,d):
    sn,co=np.sin(t),np.cos(t);x=np.arcsin(np.clip(abs(co),0,1));q=np.clip((x-.205)/.04,0,1)
    from scipy.special import betainc
    I=betainc(55,5,sn**2);S=q**4*(35-84*q+70*q*q-20*q**3);rq=2*sn**109*co**9/beta(55,5)
    rx=d*(rq*S+(I-1)*140*q**3*(1-q)**3*(-np.sign(sn*co))/.04)
    rho=.315+d*(1+(I-1)*S);N=np.column_stack((co,sn,np.zeros_like(t)));T=np.column_stack((-sn,co,np.zeros_like(t)))
    return rho,rx,N,T
class Waist:
    def __init__(self):
        self.g,self.w=roots_legendre(36);self.t=np.unique(np.r_[np.linspace(0,np.pi/2,193),np.pi/2-.205,np.pi/2-.245])
        def primitive(d):
            u=self.t[:-1,None];dt=np.diff(self.t)[:,None];q=u+(1+self.g)*dt/2;f=rho_at(q,d);return np.c_[np.sum(f*np.sin(q)*self.w*dt/2,axis=1),np.sum(f*np.cos(q)*self.w*dt/2,axis=1)]
        ab=primitive(1.).sum(axis=0);self.d=.8845/(ab[0]-ab[1]);ab=primitive(self.d);self.v=np.r_[[[0.,0.]],np.cumsum(ab,axis=0)];self.A,self.B=self.v[-1];self.R=.315+self.d
    def xy(self,t):
        u=np.arctan2(abs(np.sin(t)),abs(np.cos(t)));j=np.minimum(np.searchsorted(self.t,u,side='right')-1,len(self.t)-2);lo=self.t[j];dt=u-lo
        q=lo[:,None]+dt[:,None]*(1+self.g)/2;f=rho_at(q,self.d)*self.w*dt[:,None]/2
        return np.c_[(self.A-self.v[j,0]-np.sum(f*np.sin(q),axis=1))*np.sign(np.cos(t)),(self.v[j,1]+np.sum(f*np.cos(q),axis=1))*np.sign(np.sin(t)),np.zeros_like(t)]
def K(z):return .52*((z/.32)**6-1)
def hermite(t,d,h):
    w=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]
    return np.array([np.polynomial.polynomial.polyval(t,np.polynomial.polynomial.polyder(v,d))*h**(i%3-d) for i,v in enumerate(w)])
def cutoff(x,a,b):
    t=np.clip((x-a)/(b-a),0,1);return 1-t**3*(10-15*t+6*t*t),-30*(t*(1-t))**2/(b-a),-60*t*(1-t)*(1-2*t)/(b-a)**2
def solve(n,c,ws,out):
    t=np.arange(n)*2*np.pi/n;rho,rp,N0,T0=theta_data(t,ws.d);r=rho[:,None];base=np.c_[1/rho,np.zeros(n),T0,np.tile([0,0,1.],(n,1)),N0];Y=np.zeros_like(base);central=np.zeros(3);ff=c['fraction'];end=.32*(1+.002/.52)**(1/6)
    radial=solve_ivp(lambda z,q:[q[1],-K(z)*q[0],np.sqrt(max(0,1-(ws.R*q[1])**2))],[0,end],[1,0,0],dense_output=True,rtol=2.3e-14,atol=1e-15,method='DOP853',max_step=.005)
    def rhs(z,v):
        J,Jp,_=radial.sol(z);kk=base[:,0]+v[:,0];m=v[:,1];kz=K(z);T=base[:,2:5]+v[:,2:5];V=base[:,5:8]+v[:,5:8];N=base[:,8:]+v[:,8:]
        nv=(m*m-kz*rho*v[:,0])/kk;nn=kz*rho+nv
        val=np.c_[der(m)/(J*rho)+Jp/J*(nn-kk),(der(nv)+kz*rp)/(J*rho)-2*Jp/J*m,-m[:,None]*N,-nn[:,None]*N,m[:,None]*T+nn[:,None]*V]
        return proj(val,ff),V.mean(axis=0)
    def profile(z,v):
        J,Jp,_=radial.sol(z);kz=K(z);state=base+v;m=state[:,1];N=state[:,8:];V=state[:,5:8];zv,_=rhs(z,v);Tz=zv[:,2:5];Tzz=proj(-zv[:,1,None]*N-m[:,None]*zv[:,8:],ff)
        H=r*J*v[:,2:5];Hz=r*(Jp*v[:,2:5]+J*Tz);Hzz=r*(-kz*J*v[:,2:5]+2*Jp*Tz+J*Tzz)
        return np.array([integral(H,central),integral(Hz,V.mean(axis=0)),integral(Hzz,zv[:,5:8].mean(axis=0))])
    nodes=np.unique(np.r_[np.linspace(0,.32,c['cells']+1),.002,.003,.12,.24,end]);z=0.;stored=[];count=0
    reached=[];lastY=Y.copy();failed=None
    for zn in nodes:
        while z<zn-1e-15:
            J=radial.sol(z)[0];speed=np.max((abs(Y[:,1])+np.sqrt(abs(K(z))))/(J*rho*(base[:,0]+Y[:,0])));h=min(c['cfl']*2*np.pi/(n*max(speed,.1)),.32/96,zn-z)
            a,ac=rhs(z,Y);b,bc=rhs(z+h/2,Y+h*a/2);d,dc=rhs(z+h/2,Y+h*b/2);e,ec=rhs(z+h,Y+h*d)
            nextY=Y+h*(a+2*b+2*d+e)/6
            if not np.all(np.isfinite(nextY)) or np.min(base[:,0]+nextY[:,0])<.01:
                failed=dict(z=z+h,kmin=float(np.nanmin(base[:,0]+nextY[:,0])),k_before=float(np.min(base[:,0]+Y[:,0])),mmax=float(np.max(abs(Y[:,1]))),step=h);break
            Y=nextY;central+=h*(ac+2*bc+2*dc+ec)/6;z+=h;count+=1
        if failed:break
        z=float(zn);stored.append(profile(z,Y));reached.append(z);lastY=Y.copy()
        if len(stored)%8==1:
            print(json.dumps(dict(n=n,accepted=z,kmin=float(np.min(base[:,0]+Y[:,0])),mmax=float(np.max(abs(Y[:,1]))))),flush=True)
    if failed:print(json.dumps(dict(n=n,stopped=failed,recovered_z=reached[-1],initial_constants=[ws.d,ws.R,ws.A,ws.B])),flush=True)
    if len(reached)<2:return None
    nodes=np.asarray(reached);Y=lastY
    return reprice(n,ws,out,radial,nodes,stored,base+Y,count,failed)
def reprice(n,ws,out,radial,nodes,stored,terminal_state,count,failed,curvature=K,profile_meta=None):
    P=np.asarray(stored);M=2*n;off=.341;u=(np.arange(M)+off)*2*np.pi/M
    R,dr,N,T=theta_data(u,ws.d);Ga=ws.xy(u);Gt=R[:,None]*T;Gtt=dr[:,None]*T-R[:,None]*N
    x=np.arcsin(abs(np.cos(u)));sg=np.sign(np.sin(u));O=np.c_[np.zeros(M),sg*(ws.B-ws.R),np.zeros(M)]
    chi,dchi,ddchi=cutoff(x,.2005,.2025);dchi*=(-np.sign(np.sin(u)*np.cos(u)))
    # The only exceptional analytic correction restores the exact meridional acceleration on the reflecting waist.
    birth=-curvature(0.);P2true=birth*(R[:,None]*N-Ga);P2raw=evaluate(P[0,2],M,off);corr=P2true-P2raw
    def uplift(y):
        fy=evaluate(y,M,off);d=evaluate(der(y),M,off);dd=evaluate(der(der(y)),M,off)
        return np.stack([fy,d,dd])
    # Exact first two angular derivatives of rho*N-Gamma for the first shared knot.
    # rho'' from the exact quintic-flat-sector formula; derivatives of each endpoint window vanish.
    sn=np.sin(u);cs=np.cos(u);q=np.clip((x-.205)/.04,0,1);f=q**4*(35-84*q+70*q*q-20*q**3)
    ds=140*q**3*(1-q)**3*(-np.sign(sn*cs))/.04;dds=420*q*q*(1-q)**2*(1-2*q)/.04**2
    from scipy.special import betainc
    it=2*sn**109*cs**9/beta(55,5);itt=2*(109*sn**108*cs**10-9*sn**110*cs**8)/beta(55,5)
    ddR=ws.d*(itt*f+2*it*ds+(betainc(55,5,sn**2)-1)*dds)
    corr1=birth*dr[:,None]*N-evaluate(der(P[0,2]),M,off);corr2=birth*(ddR[:,None]*N+dr[:,None]*T)-evaluate(der(der(P[0,2])),M,off)
    cfull=np.asarray([corr,corr1,corr2]);records=[];rim=None
    for i,(lo,hi) in enumerate(zip(nodes[:-1],nodes[1:])):
        h=hi-lo;A=np.array([uplift(v) for v in [*P[i],*P[i+1]]])
        if i==0:A[2]+=cfull
        for s in ([0,.2113248654051871,.5,.7886751345948129,1] if i==len(nodes)-2 else [0,.2113248654051871,.5,.7886751345948129]):
            z=lo+h*s;J,Jp,zh=radial.sol(z);Jpp=-curvature(z)*J;zp=np.sqrt(1-(ws.R*Jp)**2);zpp=-ws.R**2*Jp*Jpp/zp
            vv=np.einsum('ij,jlmk->ilmk',np.array([hermite(s,o,h) for o in range(3)]),A)
            dens=np.array([(1-J)*O+np.array([0,0,zh]),-Jp*O+np.array([0,0,zp]),-Jpp*O+np.array([0,0,zpp])]);fac=cutoff(z,.002,.003)
            if fac[0] or fac[1] or fac[2]:
                W=vv.copy()
                for iz,io in ((0,0),(0,1),(1,0),(0,2),(1,1),(2,0)):
                    for dz in range(iz+1):
                        for du in range(io+1):
                            a=comb(iz,dz)*comb(io,du)*fac[dz]*[chi,dchi,ddchi][du];b=(dens[iz-dz] if io==du else 0)-W[iz-dz,io-du];vv[iz,io]+=a[:,None]*b
            six=np.array([J*Ga+vv[0,0],J*Gt+vv[0,1],Jp*Ga+vv[1,0],J*Gtt+vv[0,2],Jp*Gt+vv[1,1],Jpp*Ga+vv[2,0]])
            vals=diagnostics(six,J,R);records.append(dict(z=z,**vals))
            if i==len(nodes)-2 and s==1:rim=six
    worst=max(records,key=lambda a:a['relative_gram']);wf=max(records,key=lambda a:a['r_kappa']);wsu=min(records,key=lambda a:a['support']);wr=max(records,key=lambda a:a['point_radius'])
    name=out/f"waist-split-beta-shared-full-belt-{n}.npz";np.savez_compressed(name,residual_shared_jets=P,nodes=nodes,terminal_state=terminal_state,waist_constants=[ws.A,ws.B,ws.R,ws.d],rim_sample=rim,offset=off,profile=([.32,.52,6,.205,.04] if profile_meta is None else profile_meta),fractions=[.2005,.2025,.002,.003])
    rec=dict(n=n,radial_cells=len(nodes)-1,steps=count,rows=len(records),worst_gram=worst,worst_focal=wf,worst_support=wsu,worst_point=wr,terminal=records[-1],stopped=failed,full_member=hashlib.sha256(name.read_bytes()).hexdigest())
    print(json.dumps(rec),flush=True);(out/f"independent-full-belt-{n}.json").write_text(json.dumps(dict(summary=rec,prices=records),allow_nan=False));return rec
def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);ws=Waist()
    for n in c['angles']:solve(n,c,ws,out)
if __name__=='__main__':main()
