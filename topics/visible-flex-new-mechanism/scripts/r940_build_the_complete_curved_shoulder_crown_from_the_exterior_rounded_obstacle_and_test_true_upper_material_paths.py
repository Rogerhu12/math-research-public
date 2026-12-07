"""True curved shoulders, certified core normal cone, sphere contact and a path graph on the new initial body."""
import json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import directed as d
import rangegate as rg
q=d.q
S=F(98,25);RC=F(1997,1000);RP=F(499,500);H=F(8,25);D=RC-RP;CZ=F(7803,2500)
S0,R,r,h,w,cz=map(float,(S,RC,RP,H,D,CZ))
OUT=Path('out')
xi=math.sqrt(.999999/1.000001)
def wsave(name,data):
    (OUT/name).write_text(json.dumps(data,indent=1))
def geom(obj):
    cells=[]
    def box(j,a,b):
        T=(a+b)/2;X,T=obj.loc(j,T);v=obj.lengths[j]*q((b-a)/2)
        lo=lambda x,e:d.bnd(x-e,x+e)
        x,z=map(lambda i:lo(i,v),X)
        tx,tz=map(lambda i:lo(i,v),T)
        ox=x;oz=z-q(CZ)
        m=ox*tz-oz*tx+q(D)
        Q=d.inner(X,T);e=(1+d.R)*v;Qx,Qz=[lo(u,e) for u in Q]
        g=q(S)**2-Qx**2-(Qz-q(CZ))**2
        # numerator of d/dv at v=0 is h, at pi/2 is m.
        if m>q(F(1,2)) and g>q(F(46,100))**2:
            cells.append([j,str(a),str(b),rg.lo(m),rg.lo(g)]);return
        if b-a<F(1,32768):raise ArithmeticError(('initial-edge-box-inconclusive',j,a,b))
        box(j,a,(a+b)/2);box(j,(a+b)/2,b)
    for j in range(len(obj.lengths)):box(j,F(0),F(1))
    assert sum(F(v[2])-F(v[1]) for v in cells)==len(obj.lengths)
    radius=q(RC)/(1+(q(H)/q(S))**2/(1-((q(RC)+q(H))/q(S))**2)).sqrt()
    assert radius-q(RP)>q(F(98885,100000))
    poles=d.boundary_cert(obj,[(F(0),CZ)])
    rec=dict(Rc=str(RC),r=str(RP),S=str(S),h=str(H),core_normal_radius=str(radius),
        physical_radius=str(radius-q(RP)),diameter=str(2*(S+RP)),coverage=len(cells),
        min_support_micro=min(x[3] for x in cells),min_roof_height_squared_micro=min(x[4] for x in cells),
        pole_winding=poles,cells=cells)
    wsave('entire-initial-core-and-all-contact-regimes.json',rec)
    print('ENTIRE_CURVED_INITIAL_CORE',json.dumps({k:v for k,v in rec.items() if k!='cells'}),flush=True)
def eval_initial(obj,ls):
    ca=[];ta=[]
    for l in ls:
        j,u=obj.nearest_label(l);c,t=obj.loc(j,u)
        ca.append(list(map(d.nominal,c)));ta.append(list(map(d.nominal,t)))
    c=np.array(ca);t=np.array(ta);n=np.column_stack((t[:,1],-t[:,0]))
    o=np.array([0,cz]);cc=c-o;m=np.sum(cc*n,axis=1)+w;k=np.sum(cc*t,axis=1)
    at=lambda v:h*h+R*R+k*k+m*m-2*R*m*np.cos(v)+2*R*h*np.sin(v)-S0*S0
    a=np.zeros(len(c));b=a+np.pi/2
    plane=at(b)<=0
    for _ in range(52):
        mid=(a+b)/2;I=at(mid)<0;a=np.where(I,mid,a);b=np.where(I,b,mid)
    v=np.where(plane,np.pi/2,(a+b)/2)
    p=c+(w-R*np.cos(v))[:,None]*n
    end=p.copy();planeR=math.sqrt(S0*S0-(h+R)**2)
    end[plane]=o+(p[plane]-o)*planeR/np.linalg.norm(p[plane]-o,axis=1)[:,None]
    hy=h+R*np.sin(v)
    pack=lambda u,y:np.column_stack((u[:,0],y+np.zeros(len(u)),u[:,1]))
    ns=pack((end-o)/S0,hy/S0);n0=pack(np.cos(v)[:,None]*n,-np.sin(v))
    dot=np.sum(n0*ns,axis=1);ph=np.arccos(np.clip(dot,-1,1))
    ef=(ns-dot[:,None]*n0)/np.sin(ph)[:,None]
    return c,n,v,plane,p,end,hy,ns,n0,ef,ph,pack
def upper_sphere(p):
    o=p-np.array([0,cz]);y=np.sqrt(S0*S0-np.sum(o*o,axis=1))
    return np.column_stack(((1+r/S0)*p[:,0],(1+r/S0)*y,cz+(1+r/S0)*o[:,1]))
def graph(obj,nl):
    ls=np.arange(nl)*float(sum(obj.lengths))/nl
    c,n,v,plane,p,end,hy,ns,n0,ef,ph,pack=eval_initial(obj,ls)
    points=[];labels=[];receivers=[];Q=c-r*n
    def add(st,xyz,ids,frac):
        ids=np.asarray(ids);k=sum(map(len,points));points.append(xyz)
        labels.extend((st,int(i),float(frac)) for i in ids)
        return k+np.arange(len(ids))
    idx=np.arange(nl)
    for y in (0.,.10,.20,.30,h):
        ii=add('wall',pack(c,y),idx,y)
        if y==.30:receivers.append((ii,idx.copy(),np.zeros(nl)))
    for f in np.linspace(0,1,26)[1:]:
        a=f*v;xx=c+(w*(1-np.cos(a)))[:,None]*n;yy=h+w*np.sin(a)
        ii=add('side',pack(xx,yy),idx,f)
        if round(f*25) in (3,9,15,20,25):
            # Arc follows the smoothed nearest surface up to Hausdorff perturbation;
            # use the real initial Euclidean chord for both hinge lower bounds.
            L=(h-.30+w*a)/xi+1e-12
            horizontal=w*(1-np.cos(a))
            B0=xi*np.hypot(horizontal,yy-.30)-1e-12
            C0=xi*np.hypot(horizontal,yy-.05)-1e-12
            rh=.983599999999
            sa=.25;z=(np.cosh((sa+L)/rh)-np.cosh(C0/rh))/(2*np.sinh(sa/rh)*np.sinh(B0/rh))
            ang=2*np.arcsin(np.sqrt(np.clip(z,0,1)))
            turn=np.maximum(0,np.minimum(np.pi/2-ang,L/rh))
            E=np.where(ang>=np.pi/2,L,rh*(np.cos(ang)-np.cos(ang+turn))+L-rh*turn)
            receivers.append((ii,idx.copy(),E))
    pick=idx[plane]
    for f in np.linspace(0,1,11)[1:]:
        px=p[pick]+f*(end[pick]-p[pick]);add('plane',pack(px,h+R-r),pick,f)
    foot=pack(end,hy)
    for f in np.linspace(0,1,42):
        theta=f*ph;xyz=foot+r*(np.cos(theta)[:,None]*n0+np.sin(theta)[:,None]*ef)
        add('arc',xyz,idx,f)
    for f in np.linspace(0,1,32):
        part=Q+f*(p-Q);add('sphere-normal-strip',upper_sphere(part),idx,f)
    for f in np.linspace(0,1,10)[1:]:
        part=p[pick]+f*(end[pick]-p[pick]);add('sphere-outer-strip',upper_sphere(part),pick,f)
    xx,zz=np.meshgrid(np.arange(-4,4,.055),np.arange(-1,6,.055));grid=np.c_[xx.ravel(),zz.ravel()]
    wind=np.zeros(len(grid),dtype=np.int16)
    for a,b in zip(Q,np.roll(Q,-1,axis=0)):
        x,z=grid.T;det=(b[0]-a[0])*(z-a[1])-(b[1]-a[1])*(x-a[0])
        wind+=((a[1]<=z)&(z<b[1])&(det>0)).astype(np.int16)-((b[1]<=z)&(z<a[1])&(det<0)).astype(np.int16)
    grid=grid[wind!=0]
    # Keep an interior clearance from the approximate polygon; directed reprojection is separate.
    ds=cKDTree(Q).query(grid)[0]
    grid=grid[ds>1.998*(ls[1]-ls[0])/2+.006]
    add('sphere-interior',upper_sphere(grid),np.arange(len(grid)),0.)
    X=np.vstack(points);ref,back=np.unique(np.round(X,11),axis=0,return_inverse=True)
    tree=cKDTree(ref);_dist,j=tree.query(ref,k=32,distance_upper_bound=.24)
    i=np.repeat(np.arange(len(ref)),31);jj=j[:,1:].ravel();mask=jj<len(ref)
    i=i[mask];jj=jj[mask];ch=np.linalg.norm(ref[i]-ref[jj],axis=1)+1e-10
    cost=2*.98884*np.arcsin(ch/(2*.98884))
    G=coo_matrix((cost,(i,jj)),shape=(len(ref),len(ref))).tocsr()
    picks=np.arange(0,nl,3);sources=np.concatenate([back[t[0][picks]] for t in receivers])
    src_l=np.tile(ls[picks],len(receivers));src_E=np.hstack([t[2][picks] for t in receivers])
    print('TRUE_CURVED_CROWN_GRID',nl,len(ref),G.nnz,len(sources),len(pick),float(v.min()),float(v.max()),flush=True)
    si=np.concatenate([t[0][picks] for t in receivers]);original=np.unique(back,return_index=True)[1]
    forms={};terminal={}
    for phase in ('.80','.815','.817','.820','.824','.830'):
        T=d.Longitude(F(phase));C=[]
        for l in ls[picks]:
            j,u=T.nearest_label(l);c1,t1=T.loc(j,u);C.append(list(map(d.nominal,c1)))
        terminal[phase]=np.tile(np.asarray(C),(len(receivers),1))
    for i0 in range(0,len(sources),30):
        sel=sources[i0:i0+30];dist,pre=dijkstra(G,directed=False,indices=sel,return_predecessors=True)
        dis=dist[:,sources]
        delta=np.abs(src_l[i0:i0+len(sel),None]-src_l[None,:]);P=float(sum(obj.lengths))
        mask=np.minimum(delta,P-delta)>2
        for phase,Y in terminal.items():
            ch=np.linalg.norm(Y[i0:i0+len(sel),None,:]-Y[None,:,:],axis=2)
            ex=ch-dis/xi-src_E[i0:i0+len(sel),None]-src_E[None,:]
            ex=np.where(mask,ex,-np.inf);i,j=np.unravel_index(np.argmax(ex),ex.shape);val=float(ex[i,j])
            if phase in forms and val<=forms[phase][0]:continue
            k=sources[j];seq=[k]
            while k!=sel[i]:
                k=int(pre[i,k])
                if k<0:raise ArithmeticError('missing finite predecessor')
                seq.append(k)
            seq=seq[::-1];forms[phase]=(val,dict(labels=[labels[original[k]] for k in seq],
                initial_nodes=ref[seq].tolist(),a_material=labels[si[i0+i]],b_material=labels[si[j]],
                l=[src_l[i0+i],src_l[j]],penalties=[src_E[i0+i],src_E[j]],routelength=dis[i,j],
                terminal_chord=ch[i,j]))
    wsave('new-curved-crown-graph-'+str(nl)+'.json',forms)
    np.savez_compressed(OUT/('new-curved-crown-graph-'+str(nl)+'.npz'),ls=ls,v=v,plane=plane,
         c=c,n=n,p=p,end=end,hy=hy,Q=Q,xyz=ref,grid=grid,source=sources,source_l=src_l,source_E=src_E)
    print('CURVED_CROWN_NEW_HARD_WINDOWS',nl,json.dumps({p:[a,b['l'],b['routelength'],b['penalties']] for p,(a,b) in forms.items()}),flush=True)
def main():
    OUT.mkdir(exist_ok=True);obj=d.Longitude(F(261125,262144));geom(obj)
    for n in (384,648):graph(obj,n)
if __name__=='__main__':main()
