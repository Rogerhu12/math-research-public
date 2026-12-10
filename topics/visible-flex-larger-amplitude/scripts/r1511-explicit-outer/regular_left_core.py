"""New regular-pole completion of the left side of the literal R1511 analytic core.
The archived right-lobe shooting function is never called. Pole and interface
are actual matched meridians. Each real mode is separately amplitude-normalized
to the same analytic core, after comparing both jets at its left end.
"""
import json,hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
raw=Path('actual_r1511_outer.py').read_bytes()
assert len(raw)==14032
text=raw.decode().split('case=os.environ.get("SCIENCE_INPUT","n4-b10")')[0]
C={'__file__':str(Path('actual_r1511_outer.py').resolve())};exec(compile(text,'actual_r1511_outer_source','exec'),C)
A,aa,T=C['A'],C['AA'],C['T'];left=C['left'];rl=.6*left[0];vleft=left[1];wleft=.48*C['lam']*np.exp(2*aa*T)*vleft
modes=np.array([2,3]);m=modes*modes;f0,fr0,far0=C['core_modes'](np.array(-T))
target=np.stack([f0,rl*fr0],axis=1);tr=target/np.linalg.norm(target,axis=1)[:,None]
def ext(x,y):
    xx,v=y;r0=rl/.6*np.exp(x);xxd=r0/v
    return [xxd,(2*aa*v+(xx*xx-A)*r0)*xxd]
ex=solve_ivp(ext,(0,-.0101),[-T,vleft],method='DOP853',rtol=1.5e-13,atol=2e-15,max_step=.0002,dense_output=True)
assert ex.success and ex.y[1].min()>0
def sm(z):
    z=np.asarray(z);a=np.clip(z,0,1)
    return a**3*(10-15*a+6*a*a),30*a*a*(1-a)**2
class Left:
    def __init__(self,n,j,L):
        self.n=n;self.j=j;self.L=L;self.x=x=np.linspace(-L,0,2*n+1);self.h=L/n;self.r=r=rl*np.exp(x)
        self.z=np.log(wleft)+x;self.zp=np.ones_like(x)
        mask=x>=-.01;xx,v=ex.sol(x[mask]);lext=np.log(.48*C['lam'])-2*aa*xx+np.log(v)
        k=(xx*xx-A)*(r[mask]/.6)**2/v**2
        cut,cd=sm((x[mask]+.01)/.008);cd/=.008
        self.zp[mask]+=cut*(k-1)+cd*(lext-self.z[mask]);self.z[mask]+=cut*(lext-self.z[mask])
        t=(x+L)/(L-.026);sw,swp=sm((t-.10)/.70)
        B=[1-sw];BD=[-swp/(.70*(L-.026))]
        radius=.165 if j==7 else .115
        for pos in np.linspace(radius,1-radius,j):
            b=(t-pos)/radius;v=np.maximum(1-b*b,0)
            B.append(v**5);BD.append(-10*b*v**4/(radius*(L-.026)))
        self.B=np.stack(B,axis=1);self.BD=np.stack(BD,axis=1)
        self.mem=None
    def run(self,c,want=False,ret_field=False):
        if not want and not ret_field and self.mem is not None and np.array_equal(c,self.mem):return self.st
        lw=self.z+self.B@c;k=self.zp+self.BD@c
        w=np.exp(lw);sn=w/np.sqrt(1+w*w)
        Kp=sn/self.r;Km=k*sn/(self.r*(1+w*w));Cval=np.maximum(Kp,abs(Km))
        nc=len(c);y=np.zeros((2,2,nc+1));y[:,0,0]=1.;y[:,1,0]=modes
        saved=[y[:,:2,0].copy()]
        def dyn(yy,i):
            v=yy[:,1];z=m[:,None]*yy[:,0]-v
            a=v+k[i]*z
            a[:,1:]+=z[:,0,None]*self.BD[i]
            return np.stack([v,a],axis=1)
        h=self.h
        for h0 in range(0,2*self.n,2):
            p=dyn(y,h0);q=dyn(y+h*p/2,h0+1);r=dyn(y+h*q/2,h0+1);s=dyn(y+h*r,h0+2)
            y=y+(h/6)*(p+2*q+2*r+s)
            if want or ret_field:saved.append(y[:,:,0].copy())
        v=y[:,:,0];vy=y[:,:,1:];ln=np.linalg.norm(v,axis=1);vn=v/ln[:,None]
        perp=np.stack([-tr[:,1],tr[:,0]],axis=1)
        fit=np.einsum('ij,ij->i',vn,perp)
        dfit=np.einsum('ij,ijd->id',perp-fit[:,None]*vn,vy)/ln[:,None]
        if want or ret_field:
            arr=np.stack(saved);beta=np.einsum('ij,ij->i',target,v)/ln**2
            f=arr[:,:,0]*beta[None];fr=arr[:,:,1]*beta[None]/self.r[::2,None]
            fpp=k[::2,None]*(f*m[None]/self.r[::2,None]-fr)/self.r[::2,None]
            rstart=self.r[0];wrp=wleft*np.exp(c[0])/rl
            if ret_field:return dict(r=self.r[::2],f=f,fr=fr,frr=fpp,w=w[::2],k=k[::2],controls=c,leftCoreAmplitude=beta,
                                      exactPolePowerCoefficient=beta/rstart**modes)
            return dict(sines=fit.tolist(),scale=beta.tolist(),matchedF=(f[-1]-f0).tolist(),matchedFr=(fr[-1]-fr0).tolist(),
                        matchedFrr=(fpp[-1]-far0).tolist(),maxF=np.max(abs(f),axis=0).tolist(),
                        maxFr=np.max(abs(fr),axis=0).tolist(),maxFrr=np.max(abs(fpp),axis=0).tolist(),
                        C=float(max(Cval.max(),wrp)),Cp=float(Kp.max()),Cm=float(np.max(abs(Km))),originC=float(wrp),
                        maxSlope=float(w.max()),extremeRadius=float(self.r[np.argmax(Cval)]),rstart=float(rstart),rl=float(rl))
        Dp=Kp[:,None]*self.B/(1+w*w)[:,None]
        Dm=(sn/(self.r*(1+w*w)))[:,None]*self.BD+Km[:,None]*(1-3*sn*sn)[:,None]*self.B
        idx=np.linspace(0,len(k)-1,75,dtype=int)
        aa=abs(Km[idx])-2.66;bb=Kp[idx]-2.66
        residual=np.r_[12*fit,.10*np.maximum(0,aa),.10*np.maximum(0,bb),.0007*c]
        jac=np.vstack([12*dfit,.10*((aa>0)*np.sign(Km[idx]))[:,None]*Dm[idx],.10*(bb>0)[:,None]*Dp[idx],.0007*np.eye(nc)])
        self.st=[residual,jac,fit,dfit];self.mem=c.copy();return self.st
def main():
    ret=[];fields={}
    for j,L,n in [(7,1.7,280),(7,2.6,360),(10,2.2,420),(10,3.1,540)]:
        a=Left(n,j,L);fine=Left(n*6,j,L);kk=np.arange(j+1)
        for seed,c in enumerate([np.zeros(j+1),.65*np.cos(kk*2.4),-.78*np.sin(.8+kk*2.1)]):
            b=least_squares(lambda u:a.run(u)[0],c,jac=lambda u:a.run(u)[1],bounds=(-3.6,3.6),max_nfev=48,ftol=3e-10,xtol=3e-10,gtol=3e-10)
            # Independent dense left shooting removes the mesh mismatch to the actual core.
            v=b.x.copy();hist=[]
            for t in range(7):
                _,_,f,dk=fine.run(v);sv=np.linalg.svd(dk,compute_uv=False);hist.append([float(abs(f).max()),float(sv[-1])])
                if abs(f).max()<5e-13:break
                dv=-np.linalg.pinv(dk,rcond=1e-13)@f
                scale=min(1,.20/np.maximum(1e-20,np.max(abs(dv))));v=np.clip(v+dv*scale,-3.6,3.6)
            coarse=a.run(b.x,True);end=fine.run(v,True)
            out=dict(J=j,L=L,n=n,independentN=6*n,seed=seed,nfev=int(b.nfev),budget=48,polish=hist,coarse=coarse,fine=end)
            print('TRUE_LEFT_CORE '+json.dumps(out),flush=True);ret.append(out)
            if max(abs(np.array(end['sines'])))<2e-7:
                for name,w in fine.run(v,ret_field=True).items():fields[f'J{j}_L{L}_s{seed}_'+name]=w
    dest=Path('left_native');dest.mkdir(exist_ok=True)
    np.savez_compressed(dest/'all_matched_left_fields.npz',**fields)
    (dest/'all_left_original_rows.json').write_text(json.dumps(ret))
if __name__=='__main__':main()