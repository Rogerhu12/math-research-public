"""Recover the lost continuous path budget on the actual fourteen-step physical cap by pricing only its long chord edges."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from r940_recover_a_smooth_positive_material_chart_from_two_full_disk_elliptic_maps_of_the_attained_fourteenth_polar_cap import (mesh,ContactSupport,IntegralClock,sphere_fields,TAU)
from r940_change_the_actual_chiral_spatial_reciprocal_radius_and_positive_material_clock_with_the_complete_metric import sphere

def sample(S,C,x,edge,t):
    a,b,w,z=edge;p=a+(b-a)*t;l=w+(z-w)*t;bd=S.boundary(p)
    y=l*l*(np.pi/2-bd['b']);v=bd['b']+y
    if w==z==0:
        return bd['X'],bd['Xphi'][1]*(b-a),v,bd['N'],0*t,0*t
    X,N,R,e,f=S.world(p,y,bd,regular=not np.any(y))
    slope=(1-l*l)*bd['bp']*(b-a)+2*l*(z-w)*(np.pi/2-bd['b'])
    s=np.cos(v)*(b-a);dX=(R[:,0]*slope+R[:,1]*s)[:,None]*e+(R[:,1]*slope+R[:,2]*s)[:,None]*f
    O=C.O;Y=X-O;r=np.linalg.norm(Y,axis=1);om=Y/r[:,None]
    az=np.arctan2(om[:,1],om[:,0]);el=np.arcsin(np.clip(om[:,2],-1,1));_,ev,ep=sphere(az,el)
    coef=sphere_fields(az,el,C)[:,:3]@x[:63];val=coef[:,0];g=coef[:,1,None]*ev+coef[:,2,None]*ep
    j=1+r*val;dv=val*np.sum(om*dX,axis=1)+np.sum(g*dX,axis=1)
    return O+Y/j[:,None],dX/j[:,None]-Y*(dv/j**2)[:,None],v,N,R[:,0],R[:,2]
def price(S,C,x,edge,order):
    tt,ww=np.polynomial.legendre.leggauss(order);sp=[0.,1e-8,1e-7,1e-6,1e-5,.0001,.001,.01,.1,1.] if edge[2]==0 and edge[3]>0 else [0.,1.]
    return sum((hi-lo)/2*np.dot(ww,np.linalg.norm(sample(S,C,x,edge,lo+(hi-lo)*(tt+1)/2)[1],axis=1)) for lo,hi in zip(sp,sp[1:]))
def probe(S,C,x,edge):
    intervals=[(0.,1.)];hist=[]
    for k in range(27):
        chosen=[];best=None
        for lo,hi in intervals:
            t=np.linspace(lo,hi,9);X,d,v,N,A,B=sample(S,C,x,edge,t);ch=np.linalg.norm(np.diff(X,axis=0),axis=1);s=np.linalg.norm(d,axis=1);pred=(hi-lo)/16*(s[:-1]+s[1:]);i=int(ch.argmax())
            row=dict(depth=k,lo=float(t[i]),hi=float(t[i+1]),chord=float(ch[i]),trapezoid=float(pred[i]),
               latitude=[float(v[i]),float(v[i+1])],normal=N[i:i+2].tolist(),positions=X[i:i+2].tolist(),speeds=s[i:i+2].tolist())
            chosen.extend((float(ch[a]),t[a],t[a+1]) for a in np.argsort(ch)[-3:])
            if best is None or row['chord']>best['chord']:best=row
        hist.append(best)
        intervals=[(a,b) for _,a,b in sorted(chosen,reverse=True)[:3] if b-a>1e-13]
        if not intervals:break
    return hist
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    src=f('attained-physical-reciprocal-radius-material-clock-and-comparison-spd.npz')
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg['physical_sha']
    x=np.load(src)['coefficients']
    S=ContactSupport(np.load(f('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg);C=IntegralClock(S,{**cfg,'velocity_width':.08})
    allrows=[]
    for nr,n,order,threshold in [[31,83,7,.599],[53,143,4,.60]]:
        off=.317;X,*_=mesh(S,C,x,n,nr,off);w=np.sqrt(np.arange(nr+1)/nr);az=TAU*(np.arange(n)+off)/n
        sel=[]
        for m in range(nr):
            for j in range(n):
                i=m*n+j
                for h,end,edge in [('angular',m*n+(j+1)%n,(az[j],az[j]+TAU/n,w[m],w[m])),
                    ('radial',min(nr*n,i+n),(az[j],az[j],w[m],w[m+1]))]:
                    ch=float(np.linalg.norm(X[end]-X[i]))
                    if ch>threshold:
                        q=price(S,C,x,edge,order)
                        sel.append(dict(row=m,angular_index=j,kind=h,edge=list(edge),chord=ch,old_quadrature=q,discrepancy=q-ch))
        sel.sort(key=lambda g:g['discrepancy']);row=sel[0];edge=row['edge']
        row['subdivision']=probe(S,C,x,edge);row['orders']=[price(S,C,x,edge,k) for k in [15,31,63,127]]
        print(json.dumps(dict(grid=[nr,n,order],selected=len(sel),geometry={k:v for k,v in row.items() if k!='subdivision'},
            first=row['subdivision'][0],middle=row['subdivision'][min(7,len(row['subdivision'])-1)],last=row['subdivision'][-1])),flush=True)
        allrows.append(row)
    (out/'localized-actual-long-chords-and-normal-map-velocity.json').write_text(json.dumps(allrows))
if __name__=='__main__':main()
