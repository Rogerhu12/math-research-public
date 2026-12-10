"""Spend the local planar curvature allowance while retaining a true negative shoulder of macroscopic width."""
from pathlib import Path
from math import comb
import hashlib,json,sys
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import solve_ivp
from r940_spend_a_thin_negative_shoulder_on_true_curvature_oscillations_outside_the_protected_swept_seat import Waists,diff,price,dot

def seed(n,nu,par,cfg):
    W=Waists(max(32768,n));a=W.a[:-1];w=np.asarray(par['weights']);g,f,h,j=np.einsum('i,ijn->jn',w,W.bank)
    dr=f+j;step=max(32768,n)//32768;dr0=dr[::step];r0=W.rho[::step]
    scale=par['amplitude']*min(.75/np.max(abs(dr0)/r0),np.min(np.where(dr0<0,(r0-.3005)/np.maximum(1e-40,-dr0),1e30)))
    g,f,h,dr=[z[:-1]*scale for z in [g,f,h,dr]];rad=W.rho[:-1]+dr;period=W.ds[-1]
    ix=np.arange(n)*(len(rad)//n);assert len(rad)%n==0
    u=a[ix];sp=rad[ix];T=np.c_[-np.sin(u),np.cos(u),0*u];N=np.c_[np.cos(u),np.sin(u),0*u];V=T*0;V[:,2]=1
    X=np.c_[W.x[ix],W.y[ix],0*u]+f[ix,None]*N+h[ix,None]*T
    arc=W.ds[ix]+g[ix]+h[ix]
    K=cfg['knots'];w0=2*np.pi/K;beta=BSpline.basis_element(np.arange(9.),extrapolate=False)
    coeff=[];limit=cfg['r']+.004
    for i in range(K):
        dd=(a-w0*i+np.pi)%(2*np.pi)-np.pi;mask=abs(dd)<=4*w0+2*np.pi/len(a)
        cut=min(abs((i*w0-m*np.pi/2+np.pi)%(2*np.pi)-np.pi) for m in range(4))<=4*w0
        cut|=abs((i*w0-np.pi/2+np.pi)%(2*np.pi)-np.pi)<=.205+4*w0
        coeff.append(0 if cut else cfg['fraction']*max(0,rad[mask].min()-limit))
    idx=np.floor(u/w0).astype(int);ss=u/w0-idx
    C=[np.zeros(n) for _ in range(4)];coeff=np.array(coeff)
    for o in range(-3,5):
        val=ss-o+4
        for j in range(4):C[j]+=coeff[(idx+o)%K]*np.nan_to_num(beta(val,nu=j))/w0**j
    jet=[]
    for j in range(4):
        jet.append(sum(comb(j,k)*C[k]*nu**(j-k-3)*np.sin(nu*u+(j-k)*np.pi/2) for k in range(j+1)))
    G,F,H,D=jet;rho=sp+F+D;X=X+F[:,None]*N+H[:,None]*T;arc=arc+G+H
    return rho,X,T,V,N,arc,period,dict(minrho=float(rho.min()),maxrho=float(rho.max()),amplitude=float(max(C[0])),
       four_mark_delta=float(max(np.max(abs(v[::n//4])) for v in jet)),
       protected=float(np.max(abs(np.array(jet)[:,abs(u-np.pi/2)<.205]))))
def rhs(v,Z,J,j,K):
    rho,p,a,q=Z[:,:4].T;T,V,N=np.split(Z[:,7:],3,axis=1);ra,pa=diff(Z[:,:2]).T;b=j/J;H=p*p+K*rho*rho
    return np.column_stack([-pa/a+b*rho*(1-H),K*ra/a-b*p*(1+H),b*a*H,-p/J,V-p[:,None]*T,
          (p*b)[:,None]*V,-(p*b)[:,None]*T-(K*rho)[:,None]*N,(K*rho)[:,None]*V])
def run(n,nu,par,cfg,phases=None,seed_builder=seed):
    h0=cfg['pedestal'];d=cfg['d'];tail=cfg['taper']/nu;tol=cfg['r'];HH=cfg['H']
    sp,X,T,V,N,sraw,P,meta=seed_builder(n,nu,par,cfg);Z=np.column_stack([sp,sp*0,sp*0+1,sp*0,X,T,V,N]);peak=[0.,0.,0.,1e5]
    if min(sp)<.08:return [],[]
    def jtrue(v):return np.cosh(d*v),d*np.sinh(d*v)
    def note(Z,v,J,j,K,banks):
        row=price(Z,sp,J,j,K,P,sraw,tol,HH);rho,p,a=Z[:,:3].T;T,V,N=np.split(Z[:,7:],3,axis=1)
        phi=a[:,None]*(T+p[:,None]*V);row['longitude_floor']=float(np.min(N[:,0]*phi[:,1]-N[:,1]*phi[:,0]))
        for i,k in enumerate(['shape','diam','gram']):banks[i]=max(banks[i],row[k])
        banks[3]=min(banks[3],row['P']);return row
    def advance(Z,start,end,F,K,banks,pieces):
        v=start;count=0
        for b in np.linspace(start,end,pieces+1)[1:]:
            while v<b-1e-15:
                h=min(b-v,.70*2*np.pi/n*max(.2,Z[:,2].min())/d)
                def f(v,z):
                    j=F(v);return rhs(v,z,*j,K(v))
                a=f(v,Z);c=f(v+h/2,Z+h*a/2);e=f(v+h/2,Z+h*c/2);l=f(v+h,Z+h*e)
                Z+=h*(a+2*c+2*e+l)/6;v+=h;count+=1
                if not np.isfinite(Z).all() or np.min(Z[:,:1])<.07:return None,None
            J,j=F(v);row=note(Z,v,J,j,K(v),banks)
        return Z,row
    first=note(Z,0.,1.,0.,-d*d,peak)
    Z,rr=advance(Z,0.,h0,jtrue,lambda v:-d*d,peak,9)
    if Z is None:return [],[]
    rows=[];saved=[];last=h0
    for ph in (cfg['phases'] if phases is None else phases):
        b=h0+ph/nu
        if b>last:Z,rr=advance(Z,last,b,jtrue,lambda v:-d*d,peak,1)
        if Z is None:break
        def K(v):
            t=np.clip((v-b)/tail,0.,1.);return -d*d*(1-t*t)
        obj=solve_ivp(lambda v,j:[j[1],-K(v)*j[0]],[b,b+tail],jtrue(b),dense_output=True,rtol=1e-12,atol=1e-14,max_step=tail/15)
        io=peak.copy();end,stats=advance(Z.copy(),b,b+tail,obj.sol,K,io,5)
        if end is not None:
            row=dict(frequency=nu,n=n,phase=ph,L=b+tail,first=first,seed=meta,end=stats,peak=io);rows.append(row)
            saved.append(dict(state=end,initial_speed=sp,initial_arclength=sraw,period=P,d=d,length=b+tail,J=obj.y[0,-1],Jp=obj.y[1,-1],frequency=nu,c=ph))
        last=b
    return rows,saved
def rank(r):
    f=r['end'];p=r['peak']
    return max(0,-f['translated_room'])+18*max(0,p[0]-.993)+12*max(0,p[1]-2.941)+18*max(0,-p[3])+.5*max(0,-f['longitude_floor'])+.001*p[2]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['source']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    par=json.loads(str(np.load(f)['fixed_seed']));allrows=[];kept=[]
    for nu in cfg['frequencies']:
        n=2**int(np.ceil(np.log2(max(2048,nu*cfg['points_per_wave']))))
        rows,zz=run(n,nu,par,cfg);allrows.extend(rows)
    best=min(allrows,key=rank);nu=best['frequency'];n=2**int(np.ceil(np.log2(max(4096,nu*cfg['independent_points_per_wave']))))
    rows,zz=run(n,nu,par,cfg,[best['phase']]);q=zz[0];fine=rows[0];allrows.extend(rows)
    ff=out/'fixed-width-true-negative-shoulder-and-its-physically-oscillating-terminal-mouth.npz'
    np.savez_compressed(ff,**q,waist_definition=json.dumps(par));mem=hashlib.sha256(ff.read_bytes()).hexdigest()
    (out/'all-real-frequencies-and-translated-area-phases-after-the-wide-pedestal.json').write_text(json.dumps(dict(rows=allrows,member=mem)))
    print(json.dumps(dict(summary=[[r['frequency'],r['phase'],r['end']['translated_room'],r['peak'][0],r['peak'][1],r['end']['S']] for r in allrows],fine=fine,member=mem)),flush=True)
if __name__=='__main__':main()
