"""Test regional Gauss identities and angular boundary distances on the actual fixed stadium material.

The mesh graph uses only genuine parameter-line pieces. A computed length is
a finite quadrature of a specified physical path. No geodesic lower bound
is inferred from graph optimality.
"""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from scipy.integrate import cumulative_trapezoid
import nested
from nested import h,surf,dot,measure
EPS=1.e-6

def extend(q):return np.concatenate((q,q[:,:1]),axis=1)

def tangent_data(J,frames,rad,direction):
    sh=J.shape[:-2];raw=J.reshape(-1,6,3)
    c=direction;other=3-direction
    T=raw[:,c]/np.linalg.norm(raw[:,c],axis=1)[:,None]
    E=raw[:,other]-dot(raw[:,other],T)[:,None]*T
    E/=np.linalg.norm(E,axis=1)[:,None]
    t=np.einsum('nij,nj->ni',frames,T);e=np.einsum('nij,nj->ni',frames,E)
    speed=np.linalg.norm(raw[:,c],axis=1)
    kg=dot(raw[:,3 if c==1 else 5],E)/speed**2
    val=nested.local_price(rad,(t,e,kg,speed))[0].reshape(sh)
    der=np.einsum('ni,nij,nj->n',rad[:,1:3],frames,raw[:,c])
    along=np.sqrt((1+EPS)*speed**2-der**2)/rad[:,0]
    return val,along.reshape(sh),der.reshape(sh)

def features(ref,rad,J,ids,K):
    sh=J.shape[:-2];n=np.prod(sh)
    frames=ref.table[ids,3:9].reshape(n,2,3);r=rad[ids]
    gy,ly,ry=tangent_data(J,frames,r,1)
    gs,ls,rs=tangent_data(J,frames,r,2)
    v1,v2=J[...,1,:],J[...,2,:]
    E=np.sum(v1*v1,axis=-1)
    F=np.sum(v1*v2,axis=-1)
    G=np.sum(v2*v2,axis=-1)
    ang=np.arccos(np.clip((F-rs*ry)/np.sqrt((E-ry*ry)*(G-rs*rs)),-1.,1.))
    area=np.linalg.norm(np.cross(v1,v2),axis=-1)
    dens,curve,_,lam=measure.state(r,K[ids])
    lam=lam.reshape(sh);rp=r[:,0].reshape(sh)
    alo=np.sqrt((1-EPS)*np.maximum(lam-EPS,0))*area/rp**2
    ahi=np.sqrt((1+EPS)*(lam+EPS))*area/rp**2
    return dict(gs=gs,gy=gy,angle=ang,area=area*dens.reshape(sh),
        signed=area*curve.reshape(sh),ly=ly,ls=ls,low=alo,high=ahi)

def sectors(ref,Z,stride):
    # Sixteen angular columns and sixteen radial rows of the same material
    # rectangle are compared on all three grids.
    rows=np.arange(0,len(ref.y),stride)
    theta=np.arange(0,len(ref.s),stride)
    ys=ref.y[rows]
    ns=len(theta);ds=surf.cap.PERIOD/ns
    def full(key):return extend(Z[key][rows][:,theta])
    def along_s(key):return cumulative_trapezoid(full(key),dx=ds,axis=1,initial=0)
    def area_sum(key):
        return cumulative_trapezoid(along_s(key),ys,axis=0,initial=0)
    Gs=along_s('gs');Gy=cumulative_trapezoid(full('gy'),ys,axis=0,initial=0)
    A=area_sum('area');D=area_sum('signed');ang=full('angle')
    ys0=np.round(np.linspace(0,len(ref.y)-1,17)/4).astype(int)*4//stride
    ss=np.arange(17)*ns//16
    def corners(x):return x[np.ix_(ys0,ss)]
    def mixed(x):return np.diff(np.diff(corners(x),axis=1),axis=0)
    # For positive area the lower y edge and left s edge use inward
    # conormals toward increasing coordinates. The other two signs reverse.
    contour=mixed(A)-mixed(Gs)-mixed(Gy)-mixed(ang)
    vol=mixed(D)
    return contour,vol

def gamma_distance(X,Y):
    return np.arctan2(np.linalg.norm(np.cross(X,Y),axis=-1),np.sum(X*Y,axis=-1))

def cap_vertical_weights(ref,rad,Z,select,angles):
    a=np.load('cap/cut-cap-0-actual-transitions.npz')
    ids=np.flatnonzero(ref.labels==2)
    f=ref.table[ids,3:9].reshape(-1,2,3)
    T=a['jets'][:,1]
    dr=np.einsum('ni,nij,nj->n',rad[ids,1:3],f,T)
    rate=np.sqrt((1+EPS)*dot(T,T)-dr**2)/rad[ids,0]
    ai=a['alpha'];sj=np.rint(a['s']*len(ref.s)/surf.cap.PERIOD).astype(int)%len(ref.s)
    out=np.empty((len(select)-1,len(angles)))
    aa=ref.alpha[select]
    for j,slot in enumerate(angles):
        active=sj==slot
        all_t=np.r_[aa,ai[active]]
        all_rate=np.r_[Z['ly'][select,slot],rate[active]]
        sort=np.argsort(all_t,kind='stable')
        t=all_t[sort];w=all_rate[sort]
        val=cumulative_trapezoid(w,t,initial=0)
        out[:,j]=np.diff(np.interp(aa,t,val))
    return out

def path_graph(ref,rad,R,C,stride,marks,cap=True):
    n=len(ref.s);slots=np.arange(0,n,2*stride)
    ys=np.arange(0,len(ref.y),stride);aa=np.arange(0,len(ref.alpha),stride)
    ns=len(slots);ds=surf.cap.PERIOD/ns
    circ=R['ls'][ys][:,slots]
    dy=R['ly'][ys][:,slots]
    vert=(dy[1:]+dy[:-1])*np.diff(ref.y[ys])[:,None]/2
    if cap:
        ca=C['ls'][aa][:,slots]
        if max(abs(ca[0]-circ[-1]))>1.e-6:raise ValueError('radial metric mismatch at original cap join')
        circ=np.vstack((circ,ca[1:]))
        vert=np.vstack((vert,cap_vertical_weights(ref,rad,C,aa,slots)))
    horiz=(circ+np.roll(circ,-1,axis=1))*ds/2
    nodes=np.arange(circ.size,dtype=np.int32).reshape(circ.shape)
    src=np.r_[nodes.ravel(),nodes[:-1].ravel()]
    dst=np.r_[np.roll(nodes,-1,axis=1).ravel(),nodes[1:].ravel()]
    cost=np.r_[horiz.ravel(),vert.ravel()]
    G=sparse.csr_matrix((np.r_[cost,cost],(np.r_[src,dst],np.r_[dst,src])),shape=(nodes.size,nodes.size))
    m=np.arange(marks)*ns//marks
    dist,pred=dijkstra(G,directed=False,indices=m,return_predecessors=True)
    enddist=dist[:,m]
    j=ref.hard.j;hard=j[np.arange(marks)*len(j)//marks,0].copy()
    hard/=np.linalg.norm(hard,axis=1)[:,None]
    actual=gamma_distance(hard[:,None],hard[None])
    price=actual-enddist
    np.fill_diagonal(price,-np.inf)
    u,v=np.unravel_index(np.argmax(price),price.shape)
    idx=m[v];route=[idx]
    while idx!=m[u]:
        idx=int(pred[u,idx]);route.append(idx)
        if idx<0 or len(route)>nodes.size:raise ArithmeticError('unrecoverable actual material path')
    iy,ix=np.unravel_index(np.array(route[::-1]),nodes.shape);nret=len(ys)
    raw=np.c_[iy,slots[ix]]
    raw[:,0]=np.where(iy<nret,ys[np.minimum(iy,nret-1)],len(ref.y)-1+aa[np.maximum(iy-nret+1,0)])
    return dict(marks=marks,excess=float(price[u,v]),violations=int(np.sum(price>0)/2),
        hard_indices=[int(u),int(v)],hard_spherical_distance=float(actual[u,v]),path_length=float(enddist[u,v]),
        returned_through_cap=bool(np.max(iy)>=nret),reach_height_row=int(np.max(raw[:,0]))),raw,price

def aperture_inequality(ref,r0,rad,Z0,Z,area0,area):
    # Upper disk area is calibrated at y=1.34 and each true return shell
    # is integrated in its native area element, independent of Delaunay.
    xs=np.array([abs(nested.measure.focus.solid_angle(q,surf.cap.PERIOD)) for q in ref.raw])
    low,hi=Z['low'],Z['high']
    n=len(ref.s);end=n*len(ref.y);capw=area.copy();capw[:end-n]=0;capw[end-n:end]*=.5
    lam=1-np.sum(rad[:,1:3]**2,axis=1);a=rad[:,0]**2
    refden=nested.area_density(r0)[0]
    def calc(values,terminal):
        dens=surf.cap.PERIOD*np.mean(values-Z0['area'],axis=1)
        d=cumulative_trapezoid(dens,ref.y,initial=0)
        return xs+(d[-1]-d)+capw@(terminal-refden)
    lo=calc(low,np.sqrt((1-EPS)*np.maximum(lam-EPS,0))/a)
    high=calc(hi,np.sqrt((1+EPS)*(lam+EPS))/a)
    circumference=surf.cap.PERIOD*np.mean(Z['ls'],axis=1)
    left=np.maximum(lo,0);right=np.minimum(high,4*np.pi)
    lower=np.minimum(left*(4*np.pi-left),right*(4*np.pi-right))
    margin=circumference**2-lower
    i=np.argmin(margin)
    return dict(minimum_margin=float(margin[i]),material_station=float(ref.y[i]),area_bracket=[float(lo[i]),float(high[i])],length=float(circumference[i]))

def main():
    out=Path('out');out.mkdir(exist_ok=True)
    ref=surf.Reference(.95);j,xi,r0,_=h.reference_fields(ref,None,'reference')
    bd=h.Boundary(ref.raw[0],ref.hard.j);da,_=h.weights(xi,bd)
    B=ref.table[:,12:15];K=B[:,0]*B[:,2]-B[:,1]**2
    ir=np.flatnonzero(ref.labels==0);ic=np.flatnonzero(ref.labels==1)
    if max(abs(ref.s-ref.caps))>1.e-10:raise ValueError('inconsistent angular charts')
    base=features(ref,r0,ref.raw,ir,K)
    report={}
    for name in ('original','narrow','wide','nested'):
        f=np.load('scalars/'+name+'.npz')
        rad=f['radial_two_jet'] if 'radial_two_jet' in f else f['r']
        if not np.array_equal(ref.labels,f['labels']):raise ValueError('changed material sites')
        R=features(ref,rad,ref.raw,ir,K)
        C=features(ref,rad,ref.capjet,ic,K)
        sec=[];paths=[];arrays={}
        for stride in (4,2,1):
            q,d=sectors(ref,R,stride);q0,d0=sectors(ref,base,stride)
            res=q-q0
            sec.append(dict(stride=stride,raw_initial_max=float(np.max(abs(q0))),total=float(res.sum()),
                absolute=float(abs(res).sum()),peak=float(np.max(abs(res))),direct_total=float(d.sum()),
                direct_absolute=float(abs(d).sum()),max_direct_vs_contour=float(np.max(abs(d-res)))))
            for key in ('contour','volume'):arrays[key+'-'+str(stride)]=res if key=='contour' else d
            marks=int(np.gcd(len(ref.hard.j),len(ref.s)//(2*stride)))
            record,route,price=path_graph(ref,rad,R,C,stride,marks)
            paths.append(record|dict(stride=stride))
            arrays['route-'+str(stride)]=route;arrays['price-'+str(stride)]=price
        row=dict(sectors=sec,hard_pairs=paths,isoperimetric=aperture_inequality(ref,r0,rad,base,R,None,da))
        report[name]=row
        print('ACTUAL_SPHERICAL_SECTORS_AND_PATHS',name,json.dumps(row),flush=True)
        np.savez_compressed(out/(name+'-spherical-contours-and-angular-paths.npz'),**arrays)
        (out/'all-angular-prices.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
