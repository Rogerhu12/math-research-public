"""Floating diagnostic for the complete R400 jet majorants and their forcing.
It samples a subset of slabs and therefore supplies no interval certificate.
"""
import importlib.util, json, math, sys
from pathlib import Path
import numpy as np
from scipy.fft import irfft, next_fast_len
from scipy.integrate import solve_ivp

def getcore():
    path=Path(__file__).with_name('negative-material-residual.py')
    if not path.exists(): path=Path(__file__).with_name('2026-12-05-a95a6ced-raw-angle-taylor-residual-diagnostic.py')
    spec=importlib.util.spec_from_file_location('reconstructor',path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
m=getcore()

def norms(poly,at,Fgrid,nodes,n,early):
    coeff=np.tensordot(at**np.arange(poly.shape[0]),poly,axes=1)
    z=2j*np.arange(coeff.shape[1]);p=irfft(np.stack([coeff*z**j for j in range(4)]),nodes,norm='forward')
    F,F1,F2=Fgrid
    val=np.stack([p[0],p[1]/F,p[2]/F**2-p[1]*F1/F**3,
                 p[3]/F**3-3*p[2]*F1/F**4+p[1]*(3*F1**2/F**5-F2/F**4)])
    u,v=val[:,0],val[:,1]
    x,y=(u/n,-v) if early else (u,-n*v)
    return np.max(np.abs(x)+np.abs(y),axis=1),np.max(abs(u),axis=1),np.max(abs(v),axis=1),min(abs(v[0]))

def field_budget(M,J,P,stride):
    rho,F=m.waist(M); work=next_fast_len(4*(M+8),real=True);obs=next_fast_len(8*(M+8),real=True)
    fk=2j*np.arange(F.size);workclock=irfft(F,work,norm='forward')
    c=m.CDEFAULT;g=irfft(np.stack([F*fk**k for k in range(3)]),obs,norm='forward')
    state=np.stack([np.zeros_like(rho),-rho]).astype(complex)
    h=np.pi/(2*J);data=[];edge=None
    for i in range(J):
        t=i*h;p=m.construct(state,workclock,t,h,P,c,M)
        if i%stride==0 or i==J-1:
            z=.5;s=t+z*h
            a,ak,b,bk=m.meridian(s,c);n=np.sqrt(-ak/a)
            def nn(time):
                a,ak,_,_=m.meridian(time,c);return np.sqrt(-ak/a)
            r=m.measure(p,g,c,t,h,z,obs)
            early=s<np.pi/4
            H,U,V,nu=norms(p,z,g,obs,n,early)
            res=r[0]/n+r[1] if early else r[0]+n*r[1]
            q=(np.log(nn(s+1e-8))-np.log(nn(s-1e-8)))/2e-8
            data.append(dict(s=s,H=H.tolist(),u=U.tolist(),v=V.tolist(),nu=nu,
             e=early,q=q,w=a*n if early else a,b=b,z=n*n if early else 1.,res=res.tolist(),rv=r[1].tolist(),n=n))
        state=p.sum(axis=0)
    return data

def compare(data,initial):
    t=np.array([d['s'] for d in data]);ts=np.pi/4
    vec=lambda key:np.array([d[key] for d in data])
    keys=['H','u','v','nu','q','w','b','z','res','rv','n']
    fields={k:vec(k) for k in keys}
    def rhs(s,x,early):
        j=max(0,min(len(t)-2,np.searchsorted(t,s)-1));scale=np.clip((s-t[j])/(t[j+1]-t[j]),0,1)
        row={k:p[j]*(1-scale)+p[j+1]*scale for k,p in fields.items()}
        H=row['H'];h=row['u'];k=row['v'];w,b,n=row['w'],row['b'],row['n'];z=n*n if early else 1
        re=row['res'];rv=row['rv'];Z=max(0,-row['q'] if early else row['q'])
        E=np.array(x[:3]);T=H[:3]+E;o=np.zeros(5)
        for j in range(3):
            cubic=sum(math.comb(j,i)*math.comb(j-i,jj)*E[i]*T[jj]*T[j-i-jj] for i in range(j+1) for jj in range(j-i+1))
            trans=sum(math.comb(j,l)*T[l]*E[j-l+1] for l in range(1,j+1))+sum(math.comb(j,l)*E[l]*H[j-l+1] for l in range(j+1))
            o[j]=Z*E[j]+abs(b)*(E[j]+3*z*cubic)+w*trans+re[j]
        if early:return o
        U0,U1,U2=E;M0,M1=h[0]+U0,h[1]+U1;V0,V1=x[3:];N0=k[0]+V0
        o[3]=(w*h[1]+b*(1+3*n*n*N0*N0))*V0+w*N0*U1+(w*k[1]+b*k[0]*(2*h[0]+U0))*U0+rv[0]
        o[4]=b*(1+3*n*n*N0*N0)*V1+w*N0*U2+w*h[2]*V0+w*k[2]*U0+b*((2*h[0]+U0)*k[1]*U0+3*n*n*(2*k[0]+V0)*k[1]*V0+2*(M0*M1*V0+k[0]*M1*U0+k[0]*h[0]*U1))+rv[1]
        return o
    a=solve_ivp(lambda s,x:rhs(s,x,True),(0,ts),np.r_[initial,0,0],rtol=2e-7,atol=1e-15)
    n=np.interp(ts,t,fields['n']);up=a.y[:3,-1]
    a=solve_ivp(lambda s,x:rhs(s,x,False),(ts,np.pi/2),np.r_[n*up,up[:2]],rtol=2e-7,atol=1e-15)
    x=a.y[:,-1];h=fields['u'][-1];k=fields['v'][-1];v=fields['nu'][-1];nu=v-x[3]
    if nu<=0: return {'E':x.tolist(),'end':a.t[-1]}
    b0=x[0]/nu+h[0]*x[3]/(nu*v)
    b1=x[1]/nu+h[1]*x[3]/(nu*v)+x[0]*(k[1]+x[4])/nu**2+h[0]*x[4]/nu**2+h[0]*k[1]*(2*k[0]+x[3])*x[3]/(nu**2*v**2)
    return {'E':x.tolist(),'dQ1':1.149811934815**2*b0,'dQ2':1.149811934815**2*b1,'end':a.t[-1]}
if __name__=='__main__':
    M,J,P,st=map(int,sys.argv[1:5])
    initial={2048:[6.68e-9,5e-5,.38],4096:[4.86e-11,7e-7,.011],8192:[6.4e-14,1.8e-9,5.2e-5],16384:[8.7e-18,4.7e-13,2.7e-8]}[M]
    data=field_budget(M,J,P,st)
    print(json.dumps({'M':M,'J':J,'sampleStride':st,'actual_est':compare(data,initial),'zero_seed':compare(data,[0,0,0]),'pde_ideal':compare([{**v,'res':[0.,0.,0.],'rv':[0.,0.,0.]} for v in data],initial),'maxH':np.max([v['H'] for v in data],axis=0).tolist()}))
