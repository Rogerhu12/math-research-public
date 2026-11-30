"""Blend the switched actual Cartesian correction into its original annular development with six exact zero edge jets."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import RectBivariateSpline,CubicSpline

def window(x,center,inside,outside):
    u=(abs(x-center)-inside)/(outside-inside);w=(1-np.clip(u,0,1))**3*(1+3*np.clip(u,0,1)+6*np.clip(u,0,1)**2)
    v=np.clip(u,0,1);inner=(u>0)&(u<1);h=outside-inside
    wp=np.where(inner,-30*v*v*(1-v)**2*np.sign(x-center)/h,0)
    wpp=np.where(inner,(-60*v+180*v*v-120*v**3)/(h*h),0)
    return [w,wp,wpp]

def splines(data,t,r):
    return [RectBivariateSpline(t,r,a,kx=5,ky=5,s=0) for a in data]

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--work',type=Path,required=True);d=p.parse_args().work
    with np.load(d/'cartesian-patch.npz') as f:
        r,t,x,y=(f[k] for k in ('r','theta','original_X','switched_X'))
    rows=json.loads((d/'angular-pull.json').read_text())['seq'];r0=r[len(r)//2];t0=t[len(t)//2]
    assert np.array_equal(r,np.array([a['r'] for a in rows]))
    baseline=splines(x,t,r);addition=splines(y-x,t,r)
    order=[(0,0),(0,1),(1,0),(0,2),(1,1),(2,0)]
    names=['X','Xr','Xt','Xrr','Xrt','Xtt']
    result=[]
    for mult in (1,2,4):
        rr=np.linspace(r[0],r[-1],mult*(len(r)-1)+1);tt=np.linspace(t[0],t[-1],mult*(len(t)-1)+1)
        ss=[np.array([v(tt,rr,dx=i,dy=j) for v in baseline]) for i,j in order]
        dd=[np.array([v(tt,rr,dx=i,dy=j) for v in addition]) for i,j in order]
        E,Ep,Kg=[CubicSpline(r,[a[k] for a in rows])(rr) for k in ('E','Ep','K')]
        wr=window(rr,r0,.00023,.00145);wt=window(tt,t0,.0005,.0018)
        W,Wr,Wt,Wrr,Wrt,Wtt=[wt[i][:,None]*wr[j][None,:] for i,j in order]
        J,Jr,Jt,Jrr,Jrt,Jtt=dd
        add=[W*J,Wr*J+W*Jr,Wt*J+W*Jt,Wrr*J+2*Wr*Jr+W*Jrr,Wrt*J+Wr*Jt+Wt*Jr+W*Jrt,Wtt*J+2*Wt*Jt+W*Jtt]
        new=[v+dv for v,dv in zip(ss,add)]
        def audit(z):
            X,R,T,RR,RT,TT=z;cross=np.cross(R,T,axisa=0,axisb=0,axisc=0);cross/=np.sqrt((cross*cross).sum(0))
            dot=lambda a,b:(a*b).sum(0)
            I=dot(R,R);II=dot(R,T);III=dot(T,T);gdet=I*III-II*II
            a,b,c=dot(RR,cross),dot(RT,cross),dot(TT,cross)
            mean=(a*III+c*I-2*b*II)/(2*gdet);gauss=(a*c-b*b)/gdet
            curvature=abs(mean)+np.sqrt(np.maximum(0,mean*mean-gauss))
            a=I/E-1;b=II/(rr*np.sqrt(E));c=III/rr**2-1
            metric=(abs(a+c)+np.sqrt((a-c)**2+4*b*b))/2
            U=RR[2]-Ep*R[2]/(2*E);V=TT[2]+rr*R[2]/E;C=RT[2]-T[2]/rr
            D=E*(1-(T[2]/rr)**2)-R[2]**2
            residual=(U*V-C*C-Kg*rr**2*D)/(rr*rr*E*E)
            return dict(metric=metric,curvature=curvature,abs_unprojected=np.abs(residual),signed_unprojected=residual)
        here={'entire':np.ones(W.shape,bool),'retained':W==1,'transition':(W>0)&(W<1)}
        oldres=audit(ss);newres=audit(new)
        def stats(v,ind):
            return {k:float(np.max(w[ind])) if k!='signed_unprojected' else [float(np.min(w[ind])),float(np.max(w[ind]))] for k,w in v.items()}
        res={k:dict(original=stats(oldres,i),switched_blend=stats(newres,i))for k,i in here.items()}
        edge=(W==0)&(Wr==0)&(Wt==0)&(Wrr==0)&(Wrt==0)&(Wtt==0)
        assert all(np.max(np.abs(u[:,edge]))==0 for u in add)
        result.append(dict(grid=[len(tt),len(rr)],all_six_native_array_edge_differences_zero=True,
             maximum_Cartesian_correction_by_order=[float(np.max(np.linalg.norm(u,axis=0)))for u in add],regions=res))
        if mult==1:
            f=d/'blended-C2.npz';np.savez_compressed(f,r=r,theta=t,**dict(zip(names,new)))
    out=dict(candidate='Compact C2 Cartesian correction supported inside the physical .06375 tail window, multiplied by independent quintic endpoint factors in both variables. Native source outside the support is kept by formula.',input_sha256=hashlib.sha256((d/'cartesian-patch.npz').read_bytes()).hexdigest(),complete_blended_sha256=hashlib.sha256((d/'blended-C2.npz').read_bytes()).hexdigest(),returns=result)
    (d/'blended-receipt.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
