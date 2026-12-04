"""Locate candidate extrema of both true principal curvatures and the enclosing radius."""
import numpy as np
from scipy.ndimage import maximum_filter


def measures(g,t,u):
    R=[];lo=[];hi=[]
    for i in range(0,len(t),8):
        X,S,V,SS,SV,VV=g.world_jets(t[i:i+8],u)
        dot=lambda x,y:np.sum(x*y,axis=0)
        E,F,G=dot(S,S),dot(S,V),dot(V,V)
        n=np.cross(V,S,axis=0);area=np.linalg.norm(n,axis=0);n/=area
        l,m,b=dot(n,SS),dot(n,SV),dot(n,VV)
        H=(G*l-2*F*m+E*b)/(2*area**2);K=(l*b-m*m)/area**2
        split=np.sqrt(np.maximum(0.,H*H-K))
        lo.append(split-H);hi.append(H+split);R.append(np.linalg.norm(X,axis=0))
    return np.stack([np.concatenate(a) for a in (R,lo,hi)])


def refine_extrema(g,old):
    knots=np.unique(np.r_[np.arange(g.j+1)/g.j,g.conformal_breaks,
                          1.-g.endcap.width/g.l,1.-g.endcap.width/(4*g.l)])
    if hasattr(g,'lift'):knots=np.unique(np.r_[knots,g.lift.width/g.l])
    knots=knots[(knots>=0)&(knots<=1)]
    t=np.unique(np.r_[np.linspace(0,1,307),np.linspace(0,.24,205),knots])
    u=np.linspace(0,np.pi/2,137);allm=measures(g,t,u);points=[];summary=[]
    for branch,field in enumerate(allm):
        peaks=maximum_filter(field,size=(7,7),mode='nearest')
        candidates=np.argwhere((field>=peaks-2.e-13)&(field>=field.max()-.18*max(.1,abs(field.max()))))
        ordered=sorted(candidates,key=lambda ij:-field[tuple(ij)])
        kept=[]
        for i,j in ordered:
            if any(abs(t[i]-t[ii])<.012 and abs(u[j]-u[jj])<.035 for ii,jj in kept):continue
            kept.append((i,j))
            if len(kept)>=10:break
        best=None
        for i,j in kept:
            x,y=t[i],u[j];dx=max(.002,t[min(i+1,len(t)-1)]-t[max(i-1,0)]);dy=2*(u[1]-u[0])
            for it in range(5):
                left,right=max(0.,x-dx),min(1.,x+dx)
                ts=np.unique(np.r_[np.linspace(left,right,7),x,knots[(knots>left)&(knots<right)]])
                us=np.unique(np.r_[np.linspace(max(0,y-dy),min(np.pi/2,y+dy),7),y])
                values=measures(g,ts,us)[branch];h,k=np.unravel_index(values.argmax(),values.shape)
                x,y,peak=float(ts[h]),float(us[k]),float(values[h,k])
                dx/=2.6;dy/=2.6
            point=(x,y,peak)
            if best is None or peak>best[2]:best=point
            for a in (0.,-.0007,.0007):
                for b in (0.,-.004,.004):
                    points.append((float(np.clip(x+a,0,1)),float(np.clip(y+b,0,np.pi/2))))
        summary.append(best)
    g.active_extrema=np.unique(np.asarray(points),axis=0)
    D=max(old['D_sample'],2*summary[0][2])
    k=max(old['kD']/old['D_sample'],summary[1][2],summary[2][2])
    return dict(D_sample=D,kD=k*D,support_over_D=old['support_over_D']*old['D_sample']/D,
                delta_over_D=old['material_lower']/D,adaptive_maxima=summary,active_station_count=len(g.active_extrema))


def active_rows(g,geo,geometry):
    base,cap,gap=geometry(g)
    rows=[[v] for v in base]
    for t in np.unique(g.active_extrema[:,0]):
        u=g.active_extrema[g.active_extrema[:,0]==t,1]
        items,_,_=geometry(g,grid=(np.array([t]),u))
        for accumulated,entry in zip(rows,items):accumulated.append(entry)
    out=[(np.concatenate([y[0] for y in x]),np.concatenate([y[1] for y in x])) for x in rows]
    return out,cap,gap
