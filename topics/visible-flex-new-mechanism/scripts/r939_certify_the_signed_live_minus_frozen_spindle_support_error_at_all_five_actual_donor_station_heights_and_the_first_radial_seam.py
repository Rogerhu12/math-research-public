"""Direct signed support and slope enclosures at each Hermite node of the five true stopped native sections."""
import json,sys,time
from pathlib import Path
from fractions import Fraction as Q
from types import SimpleNamespace
import numpy as np
from flint import arb,ctx
import r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter as B
import r939_enclose_the_actual_upper_free_spindle_bridge_at_all_normal_angles_using_its_shared_radial_curves_and_homogeneous_support_hessians as p
I=B.I


def reduce(c,t):
    t=t[:,None]
    while len(c.l)>1:c=(1-t)*c[:-1]+t*c[1:]
    return c[0]


def at(w,zlo,zhi,u,order):
    if np.any(zlo<w.grid[0]) or np.any(zhi>w.grid[-1]) or np.any(u<w.angle[0]) or np.any(u>w.angle[-1]):
        raise ValueError('A true material candidate leaves the stored native chart')
    k0=np.clip(np.searchsorted(w.grid,zlo,side='right')-1,0,len(w.grid)-2)
    k1=np.clip(np.searchsorted(w.grid,zhi,side='left')-1,0,len(w.grid)-2)
    k1=np.maximum(k0,k1)
    js=np.clip(np.searchsorted(w.angle,u,side='right')-1,0,w.count-1)
    L=np.full((order,len(u),3),np.inf);H=-L.copy()
    for i in range(k0.min(),k1.max()+1):
        ids=np.flatnonzero((k0<=i)&(i<=k1))
        if not len(ids):continue
        j=js[ids];c,q,ds,du=B.controls2(w,i,j)
        t=(I(np.maximum(w.grid[i],zlo[ids]),np.minimum(w.grid[i+1],zhi[ids]))-I(w.grid[i]))/ds
        v=(I(u[ids])-I(w.angle[j]))/du[:,0]
        t=I(np.maximum(0,t.l),np.minimum(1,t.h));v=I(np.maximum(0,v.l),np.minimum(1,v.h))
        def derivative(a,ax):
            if ax==0:return (len(a.l)-1)*(a[1:]-a[:-1])/ds
            return (a.l.shape[1]-1)*(a[:,1:]-a[:,:-1])/du
        def read(c):return reduce(reduce(c,t),v)
        vals=[read(c)+q]
        if order>1:
            ct=derivative(c,0);cu=derivative(c,1)
            vals.extend((read(ct),read(cu)))
        if order>3:vals.extend((read(derivative(ct,0)),read(derivative(ct,1)),read(derivative(cu,1))))
        for k,y in enumerate(vals):
            L[k,ids]=np.minimum(L[k,ids],y.l);H[k,ids]=np.maximum(H[k,ids],y.h)
    if not np.all(np.isfinite(L)) or np.any(H<L):raise ArithmeticError('Empty native material enclosure')
    return [I(l,h) for l,h in zip(L,H)]


def pilot(w,Z,angle):
    goal=float(Z)
    v=np.linspace(w.angle[0],w.angle[-1],1025);s=np.full_like(v,goal)
    X,T,U=at(w,s,s,v,3);n=np.cross(U.mid(),T.mid());azi=np.unwrap(np.arctan2(n[:,1],n[:,0]));o=np.argsort(azi)
    phi=azi[0]+(angle-azi[0])%(2*np.pi);u=np.interp(phi,azi[o],v[o]);s=np.full_like(u,goal)
    def wrap(u):return w.angle[0]+(u-w.angle[0])%(w.angle[-1]-w.angle[0])
    for _ in range(7):
        X,T,U,A,M,C=[v.mid() for v in at(w,s,s,wrap(u),6)]
        n=np.cross(U,T);ds=np.cross(M,T)+np.cross(U,A);du=np.cross(C,T)+np.cross(U,M)
        sq=n[:,0]**2+n[:,1]**2
        ps=(n[:,0]*ds[:,1]-n[:,1]*ds[:,0])/sq;pu=(n[:,0]*du[:,1]-n[:,1]*du[:,0])/sq
        dz=X[:,2]-goal;dp=np.angle(np.exp(1j*(np.arctan2(n[:,1],n[:,0])-angle)))
        zs,zu=T[:,2],U[:,2];det=zs*pu-zu*ps
        s=np.clip(s-np.clip((pu*dz-zu*dp)/det,-.025,.025),w.grid[0],w.grid[-1])
        u=wrap(u-np.clip((zs*dp-ps*dz)/det,-.29,.29))
    return s,u


def point_support(w,z,theta,atlas,subset):
    angle=[2*arb.pi()*p.aq(t) for t in theta];co=p.join([p.arf(t.cos()) for t in angle]);si=p.join([p.arf(t.sin()) for t in angle])
    s,u=pilot(w,z,np.arctan2(si.mid(),co.mid()))
    zs=p.bound(z);X=at(w,s,s,u,1)[0];err=(X[:,2]-zs).absup()
    dz=np.maximum(2e-12,2*err);l=p.DOWN(s-dz);h=p.UP(s+dz)
    lX=at(w,l,l,u,1)[0][:,2];hX=at(w,h,h,u,1)[0][:,2]
    if np.any(lX.h>zs.l) or np.any(hX.l<zs.h):raise ArithmeticError('Fixed-height material brackets failed before a node could be accepted')
    X,T,U=at(w,l,h,u,3);m=B.cross(U,T);nn=(m[:,0].sq()+m[:,1].sq()).sqrt()
    nx,ny=m[:,0]/nn,m[:,1]/nn;d=((co-nx).sq()+(si-ny).sq()).sqrt()
    if np.any(d.h>=.1):raise ArithmeticError('Approximate node has an unresolved normal angle')
    maxrho=I(float(atlas['upper'][5,subset,:].max()))
    maxb=I(float(np.maximum(abs(atlas['lower'][4,subset,:]),abs(atlas['upper'][4,subset,:])).max()))
    pi=p.arf(arb.pi());of=pi*d/3
    val=co*X[:,0]+si*X[:,1]+I(np.zeros(len(s)),(maxrho*d.sq()/2).h)
    deriv=-si*X[:,0]+co*X[:,1];e=(maxrho*of).h
    slope=-m[:,2]/nn;e2=(maxb*of).h
    return val,deriv+I(-e,e),slope+I(-e2,e2),float(d.h.max())


def main(cfg,src,out):
    ctx.prec=128;beg=time.perf_counter();op=cfg['native_clock'];meta=json.loads((src/op['info']).read_text())
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    atlas=np.load(src/'complete-native-physical-height-and-normal-angle-support-boxes.npz')
    heights=[Q(int(n),int(d)) for n,d in atlas['height_fractions']];count=int(atlas['angles'])
    with np.load(src/op['data']) as a:
        table=np.moveaxis(a['native_nodes'],3,2);w=SimpleNamespace(table=table,grid=a['native_rad'],angle=a['native_grid'],count=table.shape[1])
        curves=[doc['angular_0'][0]]
        for j in range(4):
            p0=f'released_arm_{j}_';g=[p.q(x) for x in a[p0+'poly_grid']];ns=[[p.q(v) for v in row] for row in a[p0+'poly_nodes']]
            curves.append(dict(knots=g,jets=ns+[ns[0]]))
    lo=p.q(meta['domain_lo']);stops=[p.q(meta['normalized_d'])]+[p.q(q[0]) for q in meta['released_options']['clocks']]
    def window(z):
        ids=[i for i in range(len(heights)-1) if heights[i]<=z<=heights[i+1]]
        if not ids:raise ArithmeticError('The signed stopped station is outside the directed atlas')
        return slice(ids[0],ids[-1]+1)
    result={};summary=[]
    for j,(curve,d) in enumerate(zip(curves,stops)):
        Z=lo+Q(3,2)*d;tab=p.Table.hermite(curve);PER=tab.knots[-1];angles=[q/PER for q in tab.knots[:-1]]
        if tab.knots[0]!=0 or Q(1,4) not in angles:raise ValueError('Missing signed mirror node')
        win=window(Z);h,dh,_,error=point_support(w,Z,angles,atlas,win)
        factor=p.arf(p.aq(PER)/(2*arb.pi()))
        fv=p.join([p.bound(Q(v[0])) for v in curve['jets'][:-1]])
        fd=p.join([factor*p.bound(Q(v[1])) for v in curve['jets'][:-1]])
        signed=h-fv;slope=dh-fd
        cellwidth=[];forcing=[]
        for i,(l,u) in enumerate(zip(tab.knots,tab.knots[1:])):
            v=tab.polys[i];d2=p.coeff.cert.derivative(p.coeff.cert.derivative(v,u-l),u-l)
            d2=p.coeff.cert.elevate(d2,5);rho=[p.bound(x)+factor.sq()*p.bound(y) for x,y in zip(v,d2)]
            a=l*count/PER;b=u*count/PER
            bins=np.arange(a.numerator//a.denominator-1,b.numerator//b.denominator+2)%count
            sub=I(atlas['lower'][5,win,:][:,bins].min(),atlas['upper'][5,win,:][:,bins].max())
            dif=sub-I(min(float(y.l) for y in rho),max(float(y.h) for y in rho))
            forcing.append(I(dif.absup()));cellwidth.append(p.arf(2*arb.pi()*p.aq((u-l)/PER)))
        width=p.join(cellwidth);Q0=p.join(forcing);dV=I(signed.absup());dP=I(slope.absup())
        def both(x,y):
            return I(np.minimum(x.h,y.h))
        nextV=I(np.roll(dV.h,-1));nextP=I(np.roll(dP.h,-1))
        HV=both(dV+width*dP+width.sq()*Q0/2,nextV+width*nextP+width.sq()*Q0/2)
        HP=both(dV*width+dP+width*Q0,nextV*width+nextP+width*Q0)
        axes=np.array([0,angles.index(Q(1,4))]);prefix=f'curve_{j}_'
        for key,val in dict(h_lo=signed.l,h_hi=signed.h,p_lo=slope.l,p_hi=slope.h,cell_h_abs=HV.h,
              cell_phi_abs=HP.h,cell_curvature_error_abs=Q0.h,axis_h_lo=signed.l[axes],axis_h_hi=signed.h[axes]).items():
            result[prefix+key]=val
        summary.append(dict(curve=j,actual_height=str(Z),nodes=len(angles),max_normal_chord=error,
                node_value_abs=float(dV.h.max()),node_angular_derivative_abs=float(dP.h.max()),cell_value_abs=float(HV.h.max()),cell_angular_derivative_abs=float(HP.h.max())))
    mats=[p.Table.hermite(d) for d in doc['meridians']];z=mats[0].knots[0]
    h,_,p0,er=point_support(w,z,[Q(0),Q(1,4)],atlas,window(z))
    for j,tab in enumerate(mats):
        data=doc['meridians'][j]['jets'][0]
        dv=p.bound(Q(data[0]))-h[j];dp=p.bound(Q(data[1]))-p0[j]
        result[f'radial_axis_{j}_discrepancy']=np.array([[dv.l,dv.h],[dp.l,dp.h]])
    np.savez_compressed(out/'five-directed-native-minus-frozen-angular-cells-and-first-radial-seam.npz',**result)
    data=dict(seconds=time.perf_counter()-beg,curves=summary,first_radial_knot=str(z),
              radial_discrepancies=[result[f'radial_axis_{j}_discrepancy'].tolist() for j in (0,1)])
    (out/'summary.json').write_text(json.dumps(data,allow_nan=False));print('REGISTERED_SIGNED_NATIVE_STOPS',json.dumps(data),flush=True)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
