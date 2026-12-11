"""Price the actual scaled parallels by marked distances, diameters and signed principal curvatures."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from r940_price_the_complete_material_metric_and_steiner_moment_controls_on_the_analytic_reciprocal_sphere_movie import Model,quad,physical,local_frame,markfit,unit


def coords(m,c,p):
    U=m.tab(p)[0]@c
    return p/U[:,None]


def diameter(m,c,p):
    # Every candidate is a physical chord. Refine the best 32 pair starts on S2 x S2.
    xx=coords(m,c,p);starts=[]
    for i in range(0,len(p),max(1,len(p)//192)):
        a=i
        for _ in range(5):
            b=np.argmax(np.linalg.norm(xx-xx[a],axis=1));a=np.argmax(np.linalg.norm(xx-xx[b],axis=1))
        starts.append((np.linalg.norm(xx[a]-xx[b]),min(a,b),max(a,b)))
    starts=sorted(set(starts),reverse=True)[:32]
    best=(-1,None)
    for _,a,b in starts:
        z=p[[a,b]];E=local_frame(z)
        def obj(y):
            d=z+np.einsum('nij,nj->ni',E,y.reshape(2,2));q=unit(d)
            x,N,dx,dn,T,*_=physical(m,c,q)
            K=dx@T.transpose(0,2,1)@E/np.linalg.norm(d,axis=1)[:,None,None]
            v=x[0]-x[1];grad=np.einsum('i,nij->nj',v,K)*np.array([[-1.],[1.]])
            return -.5*(v@v),grad.ravel()
        opt=minimize(obj,np.zeros(4),jac=True,method='BFGS',options={'gtol':2e-11})
        d=unit(z+np.einsum('nij,nj->ni',E,opt.x.reshape(2,2)))
        v=np.linalg.norm(np.diff(coords(m,c,d),axis=0))
        if v>best[0]:best=(v,d)
    return best


def diagnostics(m,c,p,tab):
    _,_,_,_,_,da,me,k,h=physical(m,c,p,tab)
    return da,me,np.c_[k,h]


def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    data=[np.load(next(root.rglob(f'analytic-reciprocal-sphere-6-{i}.npz'))) for i in range(3)]
    mo=np.load(next(root.rglob('degree-six-complete-physical-and-material-data.npz')))
    m=Model(6);m.centers=list(np.split(data[0]['axes'],np.cumsum([2*i+1 for i in range(6)])))
    c=np.array([b['coeff'] for b in data]);ang,w=quad(q['quadrature']);tab=m.tab(ang);ph=np.linspace(0,1,q['stations']);rows=[];table=[]
    for t in ph:
        j=min(1,int(2*t));v=2*t-j;cf=(1-v)*c[j]+v*c[j+1]
        da,me,kg=diagnostics(m,cf,ang,tab);a=w@da;h=w@me
        extrema=[]
        for k,sg in [(0,1),(1,-1),(2,1)]:
            ii=np.argsort(sg*kg[:,k])[:16];ii=[int(ii[0])]+[int(jj) for jj in ii[1:] if ang[jj]@ang[ii[0]]<.999]
            vals=[]
            for j0 in ii[:2]:
                z=ang[j0];E=local_frame(z[None])[0]
                def fun(y):
                    n=unit((z+E@y)[None]);dt=physical(m,cf,n)
                    return sg*(dt[8][0] if k==2 else dt[7][0,k])
                opt=minimize(fun,[0.,0.],method='Nelder-Mead',options={'initial_simplex':np.array([[0,0],[.025,0],[0,.025]]),'xatol':2e-7,'fatol':1e-12})
                vals.append((opt.fun,unit((z+E@opt.x)[None])[0]))
            val,d=min(vals,key=lambda a:a[0]);extrema.append(sg*val);table.append([t,k,val,*d])
        rows.append([a,h,h*h-4*np.pi*a,*extrema])
    arr=np.array(rows);A,H,e,km,kp,support=arr.T;assert e.min()>0
    s=np.sqrt(e[0]/e);off=(H[0]-s*H)/(4*np.pi)
    lo=np.minimum(s/kp+off,s*support+off);hi=-s/km-off
    D=[];pairs=[]
    for k in [0,2]:
        dk,de=diameter(m,c[k],ang);D.append(dk);pairs.append(de)
    delta=(hi.min()-lo.min())/2;r=min(lo.min()+delta,hi.min()-delta)
    bound=[s[k]*d+2*(off[k]+delta) for k,d in zip([0,-1],D)]
    marks=[];spectra=[]
    for k,j in enumerate((0,-1)):
        n=unit(data[j]['marks']);x,N,*other=physical(m,c[j],n);marks.append(s[j]*x+(off[j]+delta)*N)
    signed=markfit(*marks,q['measures'])
    for i,(n,J) in enumerate(zip(mo['directions'],mo['derivatives'])):
        t=mo['phases'][i];j=round(t*(len(ph)-1));assert abs(ph[j]-t)<1e-12
        _,_,dx,dn,E,*_=physical(m,mo['coeff'][i],n);F=(s[j]*dx+(off[j]+delta)*dn)@(E.transpose(0,2,1)@J)
        g=F.transpose(0,2,1)@F
        if i==0:L=np.linalg.inv(np.linalg.cholesky(g))
        lam=np.linalg.eigvalsh(L@g@L.transpose(0,2,1));spectra.append([lam.min(),lam.max()])
    res=dict(delta=delta,radius=r,r_over_D0=r/bound[0],shape_r_upper=np.array([lo.min(),hi.min()]).tolist(),active_times=[ph[np.argmin(lo)],ph[np.argmin(hi)]],raw_diameters=D,actual_pair_Y=bound,
             diameter_difference=bound[1]-bound[0],marked=signed,required=.3*bound[0],area0=A[0]+2*delta*H[0]+4*np.pi*delta**2,mean0=H[0]+4*np.pi*delta,
             full_gram=[np.min(spectra,axis=0).tolist(),np.max(spectra,axis=0).tolist()])
    print('BALANCED ACTUAL PARALLEL SPHERES',json.dumps(res),flush=True)
    np.savez_compressed(out/'physical-balanced-parallel-prices.npz',stations=ph,table=arr,scale=s,off=off,delta=delta,active=table,diameters=D,pairs=pairs,marks=marks,spectra=spectra)
    (out/'actual.json').write_text(json.dumps(res,indent=2))
if __name__=='__main__':main()
