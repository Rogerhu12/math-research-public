"""Shoot physical unit geodesics from the single common pole of one complete support cap. The ODE uses its radius tensor; never differentiate it in the material coordinates."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from r940_fill_the_new_meridian_pair_by_actual_ellipsoidal_rolling_centers_with_the_shared_axial_curvature import Sheets,vecdot
def normalize(Y):
    q=Y.copy();q[:,:3]/=np.linalg.norm(q[:,:3],axis=1)[:,None];q[:,3:6]-=vecdot(q[:,:3],q[:,3:6])[:,None]*q[:,:3];q[:,3:6]/=np.linalg.norm(q[:,3:6],axis=1)[:,None];return q
def price(S,ph0,tol,limit):
    Y=np.zeros((len(ph0),11));Y[:,2]=1;Y[:,3]=np.cos(ph0);Y[:,4]=np.sin(ph0);Y[:,10]=1
    pp=np.array([0.]);u,e=S.rim(pp);Y[:,6:9]=S.normal_map(pp,np.array([np.pi/2]),u,e)[0][0]
    tt=np.linspace(0,2*np.pi,8193);a=cumulative_simpson(np.linalg.norm(S.co[0](tt,1),axis=1),x=tt,initial=0);R=a[-1]/(2*np.pi)
    def diff(y):
        y=normalize(y);N=y[:,:3];T=y[:,3:6];ph=np.arctan2(N[:,1],N[:,0]);lat=np.arctan2(N[:,2],np.hypot(N[:,0],N[:,1]));ub,e=S.rim(ph)
        x,h,n,E,V,_=S.normal_map(ph,lat,ub,e);A,B,C=h[:,3],h[:,4],h[:,5];det=A*C-B*B
        if np.any((det<=0)|(A<=0)):raise ArithmeticError('nonpositive actual support radius in this ray group')
        t1,t2=vecdot(T,E),vecdot(T,V);dN=((C*t1-B*t2)/det)[:,None]*E+((A*t2-B*t1)/det)[:,None]*V
        hdot=-vecdot(dN,T)[:,None]*n;f=np.c_[dN,hdot,T,y[:,10],-y[:,9]/det]
        return f,lat-e['b'][:,0],x,ub
    def step(y,h):
        k,_,_,_=diff(y);l,_,_,_=diff(y+h*k/2);m,_,_,_=diff(y+h*l/2);n,_,_,_=diff(y+h*m)
        return normalize(y+h*(k+2*l+2*m+n)/6)
    ids=np.arange(len(Y));hist=[];rows=[];z=0.;h=.008;ys=[];accepted=0;rejected=0;minJ=1.;recovered=0.
    while len(ids) and z<limit and accepted+rejected<14000:
        h=min(h,.02,limit-z)
        k,dist,x,ub=diff(Y);one=step(Y,h);half=step(step(Y,h/2),h/2)
        err=np.max(abs(one-half),axis=1);mx=err.max()
        if mx>tol and h>3e-7:
            h*=max(.2,.86*(tol/mx)**.2);rejected+=1;continue
        fend,dend,xe,ube=diff(half);accepted+=1;recovered=max(recovered,np.linalg.norm(half[:,6:9]-xe,axis=1).max());minJ=min(minJ,half[:,9].min())
        hit=dend<=0
        for j in np.flatnonzero(hit):
            lo,hi=0.,1.;v=None
            for _ in range(30):
                s=(lo+hi)/2;v=normalize((1-3*s*s+2*s**3)*Y[j:j+1]+(3*s*s-2*s**3)*half[j:j+1]+h*(s-2*s*s+s**3)*k[j:j+1]+h*(s**3-s*s)*fend[j:j+1])
                N=v[0,:3];ph=np.arctan2(N[1],N[0]);ut,edge=S.rim(np.array([ph]));g=np.arctan2(N[2],np.hypot(N[0],N[1]))-edge['b'][0,0]
                if g>0:lo=s
                else:hi=s
            u=float(ut[0]%(2*np.pi));tag=np.interp(u,tt,a)/R;tb=S.co[0](np.array([u]),1)[0];tb/=np.linalg.norm(tb)
            rows.append([int(ids[j]),float(ph0[ids[j]]),z+h*s,tag,float(v[0,9]),float(v[0,10]),float(tb@v[0,3:6]),float(np.linalg.norm(v[0,6:9]-edge['X'][0]))])
        z+=h;Y=half[~hit];ids=ids[~hit];h*=min(1.65,.9*(tol/max(mx,1e-22))**.2)
        if accepted%30==0:hist.append([z,h,len(ids),recovered,minJ])
    return dict(rows=sorted(rows),pending=ids.tolist(),steps=accepted,rejections=rejected,maximum_position_recovery=float(recovered),minimum_sample_J=float(minJ),history=hist)
def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);fs={hashlib.sha256(f.read_bytes()).hexdigest():f for f in Path(sys.argv[2]).rglob('*.npz')};m=c['member'];d=np.load(fs[m]);S=Sheets(d,*c['shape']);reports=[]
    for n,tol in c['meshes']:
        phis=np.linspace(0,np.pi/2,n);rr=[];ok=True
        for group in np.array_split(phis,int(np.ceil(n/6))):
            try:res=price(S,group,tol,2.75)
            except (ArithmeticError,ValueError,FloatingPointError) as exc:res=dict(error=str(exc));ok=False
            if res.get('pending'):ok=False
            rr.append(res);print(json.dumps(dict(n=n,tol=tol,**res)),flush=True)
            (out/'curvature-compatible-cap-actual-polar-geodesics.json').write_text(json.dumps(reports+[dict(n=n,tol=tol,completed=ok,groups=rr)]))
        reports.append(dict(n=n,tol=tol,completed=ok,groups=rr))
if __name__=='__main__':main()
