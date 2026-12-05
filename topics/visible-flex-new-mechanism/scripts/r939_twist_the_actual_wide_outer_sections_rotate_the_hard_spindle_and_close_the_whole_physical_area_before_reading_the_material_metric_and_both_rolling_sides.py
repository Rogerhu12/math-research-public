"""Twist an actual outer height section, move its hard polar cap rigidly, and close its area."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.spatial import cKDTree

import r939_close_the_whole_widening_polar_receiver_by_a_constant_meridian_radius_and_use_its_real_parallel_in_every_mirror_normalized_section as receiver
import r939_recover_the_stored_moving_center_surfaces_change_their_noncollinear_cross_sections_and_register_every_positive_outer_orbit_without_a_height_order_assumption as before
import r939_develop_the_true_outer_two_jet_in_anisotropic_orbit_coordinates_from_a_center_support_without_inverting_outer_height as orbit
import r939_measure_the_changed_bulk_polar_receiver_and_fit_the_whole_free_center_shapes_on_separate_layouts_before_comparing_the_registered_metrics as paid

P=2*np.pi


def profiles(z):
    length=.91-.315
    t=np.clip((z-.315)/length,0.,1.)
    F=t**3*(10+t*(-15+6*t))
    F1=30*t**2*(1-t)**2/length
    F2=60*t*(1-t)*(1-2*t)/length**2
    B=64*t**3*(1-t)**3
    B1=192*t**2*(1-t)**2*(1-2*t)/length
    B2=384*t*(1-t)*(1-5*t+5*t*t)/length**2
    return np.array([B,B1,B2]),np.array([F,F1,F2])


def xy(v):
    return v[...,0]+1j*v[...,1]


def lift(v,z):
    return np.stack((v.real,v.imag,z),axis=-1)


def planar_derivatives(X,T,amp,angle):
    B,F=profiles(X[:,2])
    d=amp*B+1j*angle*F
    g=np.exp(d[0]);v=xy(X);Tv=xy(T);Tz=T[:,:,2]
    X1=lift(g*v,X[:,2])
    Tv1=g[:,None]*(Tv+(v*d[1])[:,None]*Tz)
    return X1,lift(Tv1,Tz),g,d[1],d[2]


def second(g,k,l,X,T,i,j):
    v=xy(X);a,b=xy(T[:,i]),xy(T[:,j]);s,t=T[:,i,2],T[:,j,2]
    return g*(k*(a*t+b*s)+(l+k*k)*v*s*t)


def transform_world(W,amp,angle):
    X=W[0];T=W[1:3].transpose(1,0,2)
    pos,tan,g,k,l=planar_derivatives(X,T,amp,angle);rows=[pos,tan[:,0],tan[:,1]]
    for n,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        A=W[n+3];az=A[:,2]
        av=g*(xy(A)+k*xy(X)*az)+second(g,k,l,X,T,i,j)
        rows.append(lift(av,az))
    return np.stack(rows)


def geometry(X,T,N,dN,amp,angle):
    Y,V,g,k,l=planar_derivatives(X,T,amp,angle)
    nh=xy(N)/np.conj(g)
    nz=N[:,2]-(np.conj(nh)*g*k*xy(X)).real
    cov=lift(nh,nz);size=np.linalg.norm(cov,axis=1);normal=cov/size[:,None]
    source_II=dN@T.transpose(0,2,1)
    II=.5*(source_II+source_II.transpose(0,2,1))/size[:,None,None]
    for i,j in ((0,0),(0,1),(1,1)):
        hess=second(g,k,l,X,T,i,j)
        correction=(np.conj(xy(normal))*hess).real
        II[:,i,j]-=correction
        if i!=j:II[:,j,i]-=correction
    I=V@V.transpose(0,2,1);chol=np.linalg.inv(np.linalg.cholesky(I))
    curv=np.linalg.eigvalsh(chol@II@chol.transpose(0,2,1))
    return Y,normal,curv


def cap_area(S,nphi,order,shift):
    phi=P*(np.arange(nphi)+shift)/nphi;cs=np.cos(phi);sn=np.sin(phi)
    # The polar cap left above the center cut is an exact part of a strictly convex receiver.
    # With Gauss area dm dphi, its area is the product of its two actual principal radii.
    lower=S.right.section(np.full(nphi,S.zr),phi)[1]
    m0=-lower/np.hypot(1.,lower);lo=S.zr+S.r*m0
    if min(lo)<.91:raise ArithmeticError('The vertical twist would reach the retained upper donor')
    knots=[m0]
    for c in (S.receiver.c-S.receiver.width,S.receiver.c):
        m=np.sqrt(np.maximum(0.,c*c-sn*sn))/np.maximum(1e-50,abs(cs))
        knots.append(np.clip(m,m0,1.))
    knots.append(np.ones(nphi));nodes,weights=np.polynomial.legendre.leggauss(order)
    value=np.zeros(nphi)
    for a,b in zip(knots,knots[1:]):
        m=.5*((1-nodes)*a[:,None]+(1+nodes)*b[:,None])
        c=np.sqrt(m*m+(1-m*m)*sn[:,None]**2)
        _,radius,meridian=S.receiver.profile(c.ravel(),False)
        value+=(b-a)*.5*((radius*meridian/c.ravel()).reshape(m.shape)@weights)
    return float(P*value.mean()),float(min(lo))


class Quadrature:
    def __init__(self,S,order,angles,shift):
        gl,wt=np.polynomial.legendre.leggauss(order)
        # Include every quintic meridian break, every mixture knot and both stopped-donor breaks.
        cuts=np.unique(np.r_[S.curve.x,S.zl+S.spline.t*(S.zr-S.zl),S.zl+S.d,S.zr-S.d])
        z=(cuts[:-1,None]+(1+gl)*np.diff(cuts)[:,None]/2).ravel()
        w=(np.diff(cuts)[:,None]*wt/2).ravel()
        phi=P*(np.arange(angles)+shift)/angles
        z,u=np.meshgrid(z,phi,indexing='ij');self.z=z.ravel();self.phi=u.ravel()
        self.w=np.repeat(w*P/angles,angles)
        H=np.concatenate([S.center(self.z[i:i+512],self.phi[i:i+512]) for i in range(0,len(self.z),512)],axis=1)
        v=orbit.fields(lambda z,p:H,self.z,self.phi,S.r,.18)
        self.v=v
        native=S.left.section(np.full(angles,S.zl),phi)[1]
        if max(S.zl-S.r*native/np.hypot(1.,native))>=.315:
            raise ArithmeticError('The ambient change would move the retained lower donor')
        self.cap,self.upper=cap_area(S,max(384,angles*6),max(12,order*3),shift)
        X,T=v['X'],v['T'];self.x=xy(X);self.old=xy(T);self.vertical=T[:,:,2]
        self.B,self.F=profiles(X[:,2])
    def area(self,amp,angle):
        # The planar rotation at the point cancels from the area element.
        f=np.exp(amp*self.B[0]);k=amp*self.B[1]+1j*angle*self.F[1]
        T=f[:,None]*(self.old+(self.x*k)[:,None]*self.vertical)
        flat=T[:,0]*self.vertical[:,1]-T[:,1]*self.vertical[:,0]
        det=(np.conj(T[:,0])*T[:,1]).imag
        return float(self.cap+self.w@np.hypot(abs(flat),det))
    def sample(self,amp,angle):
        v=self.v
        X,N,K=geometry(v['X'],v['T'],v['N'],v['dN'],amp,angle)
        i=np.unravel_index(abs(K).argmax(),K.shape)
        return dict(curvature=[float(K.min()),float(K.max())],peak=[float(self.z[i[0]]),float(self.phi[i[0]])],
                    radius=float(np.linalg.norm(X,axis=1).max()),weak=float(abs(X[:,1]).max()))


def physical_cloud(S,arr,n,wide,angle,amp):
    z,u,H=arr['z'],arr['phi'],arr['H']
    f=orbit.fields(lambda z,p:H,z,u,S.r,.18)
    X,N,K=geometry(f['X'],f['T'],f['N'],f['dN'],amp,angle)
    Pn,PN=paid.audit.lower_rows(n,wide.ta,109)
    phi=P*(np.arange(128)+.397)/128
    def edge(d,z):
        p=d.section(np.full(len(phi),z),phi)[1]
        return z-S.r*p/np.hypot(1.,p)
    zU=edge(S.right,S.zr);zL=edge(S.left,S.zl)
    zup=zU[None,:]+np.linspace(0.,.999,35)[:,None]*(S.body.H-zU[None,:])
    low=.09+np.linspace(0.,1.,23)[:,None]*(zL[None,:]-.09)
    def donor(d,z):
        v=np.broadcast_to(phi,z.shape).ravel();z=z.ravel();h=d.section(z,v)
        p,n,_,_=paid.op.physical.normal_data(h,z,v)
        return p,n
    A,AN=donor(S.receiver,zup);D,DN=donor(wide,low)
    A[:,:2]=lift(xy(A)*np.exp(1j*angle),A[:,2])[:,:2]
    AN[:,:2]=lift(xy(AN)*np.exp(1j*angle),AN[:,2])[:,:2]
    hard=(np.vstack((Pn[:-1],A,D,[[0,0,S.body.H]])),np.vstack((PN,AN,DN,[[0,0,1.]])))
    if hard[0].shape!=hard[1].shape:raise ArithmeticError('Unequal retained position and normal clouds')
    Y=np.vstack((X,hard[0]));out=[]
    for side,i,j,unused,depth,ct in paid.op.contacts(X,N,hard,.299):
        idx=np.argmax(depth);pair=[int(i[idx]),int(j[idx])]
        witnesses=[(Y[a%ct]*([1,1,-1] if a>=ct else [1,1,1])).tolist() for a in pair]
        out.append(dict(side=int(side),depth=float(depth[idx]),witness=witnesses))
    return dict(balls=out,curvature=[float(K.min()),float(K.max())])


def solve_area(Q,target,angle):
    def loss(a):return Q.area(a,angle)-target
    grid=np.unique(np.r_[0.,np.linspace(-.22,.22,45)])
    val=[loss(a) for a in grid];roots=[]
    for a,b,fa,fb in zip(grid,grid[1:],val,val[1:]):
        if fa==0:roots.append(a)
        if fa*fb<0:roots.append(brentq(loss,a,b,xtol=5e-14))
    if val[-1]==0:roots.append(grid[-1])
    if not roots:return None,dict(area_gap=[float(min(val)),float(max(val))])
    a=float(min(roots,key=abs));eps=1e-5
    return a,dict(roots=len(roots),slope=float((loss(a+eps)-loss(a-eps))/(2*eps)))


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','input','out'):ap.add_argument('--'+key,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());a.out.mkdir(exist_ok=True)
    opt=cfg['twisted_outer'];ar=before.Archive(a.input/'enlarged_return')
    family=ar.summary['families'][2];par=family['parameters']
    def read(key,k):return receiver.op.prior.before.read(a.input/key,cfg[key][k])
    n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
    amps=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
    F=receiver.op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amps,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
    F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
    left=receiver.old.ports.Donor(F.wide,False,.30);start=time.perf_counter_ns()
    doc=dict(status='started',phases=opt['yaw'],frames=[]);reference={};target=None;target2=None
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def retain(name,**kw):
        p=a.out/name;np.savez_compressed(p,**kw);data=p.read_bytes()
        return dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    weights=np.stack([ar.member(x['file'])['weights'] for x in family['anchors']])
    for j,fr in enumerate(family['frames']):
        t=fr['time'];raw,_,_=F.field(t);c=ar.member(fr['mirror_curve'])
        S=receiver.Body(raw.body,cfg['round_centers'],t,par,left,c['z'][0],.30,cached=(c,fr['mirror_displacements']))
        S.weights=np.einsum('i,ijk->jk',paid.audit.weights(t),weights)
        Q=Quadrature(S,4,96,.373);held=Quadrature(S,6,133,.618)
        if target is None:target=Q.area(0.,0.);target2=held.area(0.,0.)
        q=dict(t=t,parent_area=Q.area(0.,0.),held_parent_area=held.area(0.,0.),target=target,held_target=target2,
               upper_rim_min=Q.upper,cap=Q.cap,held_cap=held.cap,shapes=[])
        doc['frames'].append(q);save()
        cloud=ar.member(fr['field'])
        source_grid=[]
        for k,item in enumerate(fr.get('material',[])):
            if 'file' in item:
                w=ar.member(item['file']);source_grid.append((k,w))
                if t==0.:reference[k]=w['G']
        for yaw in opt['yaw']:
            angle=yaw*t*t*(3-2*t)
            amp,info=solve_area(Q,target,angle)
            row=dict(angle=angle,amplitude=amp,area_root=info);q['shapes'].append(row);save()
            if amp is None:continue
            row.update(area=Q.area(amp,angle),held_area=held.area(amp,angle),
                       held_difference=held.area(amp,angle)-target2,fine=held.sample(amp,angle),
                       cloud=physical_cloud(S,cloud,n,F.wide,angle,amp),material=[])
            for k,w in source_grid:
                shape=w['W'].shape;W=transform_world(w['W'].reshape(6,-1,3),amp,angle).reshape(shape)
                rel=paid.op.prior.base.earlier.relative(reference[k],W)
                G=paid.op.prior.base.earlier.gram(W)
                # The upper comparison uses its actual new rigid yaw on all six derivative vectors.
                expected=w['W'][:,-1].reshape(6,-1,3)
                expected=lift(xy(expected)*np.exp(1j*angle),expected[...,2])
                row['material'].append(dict(layout=k,relative=rel,
                   hard_transform=[float(abs(W[:,0]-w['W'][:,0]).max()),float(abs(W[:,-1]-expected).max())],
                   file=retain('twisted-'+str(j)+'-'+str(len(q['shapes']))+'-'+str(k)+'.npz',W=W,G=G,x=w['x'],u=w['u'])))
            save()
    doc['status']='complete';save()
if __name__=='__main__':main()
