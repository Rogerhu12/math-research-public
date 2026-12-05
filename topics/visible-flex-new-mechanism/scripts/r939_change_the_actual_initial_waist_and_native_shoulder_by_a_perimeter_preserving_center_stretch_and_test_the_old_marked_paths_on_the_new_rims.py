"""A physically different, equal-perimeter native center and its outer marked shoulder."""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import ctx
from scipy.linalg import eigvalsh

import r939_enclose_actual_path_vertices_on_the_certified_common_jet_initial_spindle_and_its_two_marked_hard_rims as v
import r939_bound_marked_hard_rim_distances_on_the_certified_shared_jet_initial_sphere_and_test_later_cap_heights_using_both_endpoint_tangent_planes as cat

I=v.I
ar=v.ar
f=v.f


def dot2(X,Y):
    return X[...,0]*Y[...,0]+X[...,1]*Y[...,1]


def roll(X,m,axis=0):
    return I(np.roll(X.l,m,axis=axis),np.roll(X.h,m,axis=axis))


def isum(q):
    # Summing endpoints as exact binary rationals avoids silent reduction errors.
    return I(f.wrap(sum(map(f.q,q.l))).l,f.wrap(sum(map(f.q,q.h))).h)


class Waist:
    def __init__(self,wide):
        X,N=v.hard_native(wide,0,wide.count,Q(0))
        self.C=(X-I(.30)*N)[...,:2];self.t=v.stack([-N[...,1],N[...,0]])
        self.span=roll(self.C,-1)-self.C
        self.L0=self.length(1.,1.)

    def length(self,a,b):
        A=I(np.array([a,b]));T=self.t*A;T=T/dot2(T,T).sqrt()[...,None]
        chord=self.span*A;d=dot2(chord,chord).sqrt()
        c=dot2(T,roll(T,-1))
        V=roll(T,-1);det=T[...,0]*V[...,1]-T[...,1]*V[...,0]
        if np.min(det.l)<=0 or np.min(c.l)<=0:raise ArithmeticError('Unresolved positive short turn on a true center arc')
        seg_hi=d/((1+c)/2).sqrt()
        return I(isum(d).l,isum(seg_hi).h)

    def bracket(self,a):
        if a==1:return I(1.)
        if not self.length(a,.15).h<self.L0.l or not self.length(a,8.).l>self.L0.h:
            raise ArithmeticError('The transverse scale has no verified bracket')
        ends=[]
        for side in (0,1):
            lo,hi=.15,8.
            for _ in range(31):
                mid=(lo+hi)/2;q=self.length(a,mid)
                advance=q.h<self.L0.l if side==0 else q.l<=self.L0.h
                if advance:lo=mid
                else:hi=mid
            ends.append(lo if side==0 else hi)
        return I(*ends)


def moving_marks(X,N,a,b):
    V=v.stack([N[...,0]/a,N[...,1]/b,N[...,2]])
    NN=V/v.vdot(V,V).sqrt()[...,None]
    C=X-I(.3)*N
    Y=v.stack([a*C[...,0],b*C[...,1],C[...,2]])+I(.3)*NN
    return Y,NN


def source_fields(w,ring,angles):
    J=np.arange(0,w.count,angles)
    a=w.table[:ring+1][:,J]
    X,T,U,H,M,K=[a[:,:,i,j] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    N0=np.cross(U,T);size=np.linalg.norm(N0,axis=-1)
    N=N0/size[...,None]
    d=np.stack((np.cross(M,T)+np.cross(U,H),np.cross(K,T)+np.cross(U,M)),axis=-2)
    dN=(d-np.sum(d*N[...,None,:],axis=-1)[...,None]*N[...,None,:])/size[...,None,None]
    return X,np.stack((T,U),axis=-2),N,dN


def native_fields(source,a,b,shift):
    X,P,N,dN=source;A=np.array([a,b,1.]);C=X-.30*N
    nw=N/A;mag=np.linalg.norm(nw,axis=-1);nw/=mag[...,None]
    tmp=dN/A;dd=(tmp-np.sum(tmp*nw[...,None,:],axis=-1)[...,None]*nw[...,None,:])/mag[...,None,None]
    T=(P-.30*dN)*A+.30*dd;Y=C*A+.30*nw
    G=T@T.swapaxes(-1,-2);B=dd@T.swapaxes(-1,-2)
    K=np.linalg.eigvalsh(sym_form(G,B))
    G0=P@P.swapaxes(-1,-2)
    shifted=np.roll(G,-shift,axis=1)
    eig=np.linalg.eigvalsh(sym_form(G0,shifted))
    return Y,nw,T,G,dict(curvatures=[float(K.min()),float(K.max())],
                          marked_spectrum_at_ring=[float(eig[-1].min()),float(eig[-1].max())],
                          simple_shift_whole_shoulder_spectrum=[float(eig.min()),float(eig.max())])


def sym_form(G,B):
    l=np.linalg.inv(np.linalg.cholesky(G));z=l@B@l.swapaxes(-1,-2)
    return .5*(z+z.swapaxes(-1,-2))


def distance(X,Y,n):
    D=X[:,None,:]-Y[None,:,:];return sum((D[...,k].sq() for k in range(n)),I(0.)).sqrt()


def pull_windows(X,Z,U):
    S=I(np.array([1.,1.,-1.]));k=f.wrap(Q(1000002,1000000))
    lo=-np.inf;hi=np.inf;bad=None
    for row,uu in zip((X,X*S),U):
        D=Z[None,:,:]-row[:,None,:]
        v=uu*k;z=v.sq()-D[...,0].sq()-D[...,1].sq()
        if np.min(z.h)<0:
            i,j=np.unravel_index(np.argmin(z.h),z.h.shape)
            return dict(horizontal_exclusion=True,pair=[int(i),int(j)],margin_squared=float(-z.h[i,j]))
        w=z.sqrt();lo=max(lo,float((-D[...,2]-w).l.max()));hi=min(hi,float((-D[...,2]+w).h.min()))
    return dict(horizontal_exclusion=False,necessary_height=[lo,hi])


def main(args,cfg):
    tic=time.perf_counter();ctx.prec=192;op=cfg['changing_waist']
    pp=cfg['graph_return'];tab=np.load(args.input/'graph_return'/pp['paths']['name'])
    U=tab['upper'];n=len(tab['ids'])//4;S=int(tab['scale']);assert n==48
    raw=v.yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2);ring=cfg['shifted']['ring']
    wa=Waist(wide);source=source_fields(wide,ring,5);newrows=[]
    X,N=v.hard_native(wide,ring,n,Q(1));paths=I(U[:n,:n])/S
    fraction=Q(1000001,999999);ksq=f.wrap(fraction)
    cross=[I(U[:n,n:2*n])/S,I(U[2*n:3*n,n:2*n])/S]
    doc=dict(status='running',real_initial_reference='common-jet certified spindle',
             center_perimeter=[float(wa.L0.l),float(wa.L0.h)],cases=[]);fields={}
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    for idx,a in enumerate(op['axial_scales']):
        b=wa.bracket(a);Y,NN=moving_marks(X,N,I(a),b)
        d=distance(Y,Y,3);g=d.sq()-ksq*paths.sq();np.fill_diagonal(g.l,-np.inf);np.fill_diagonal(g.h,-np.inf)
        worst=np.unravel_index(np.argmax(g.h),g.h.shape)
        good=np.triu_indices(n,1)
        rlo=float(np.max((d[good]/paths[good]).l));rhi=float(np.max((d[good]/paths[good]).h))
        row=dict(axial=a,transverse=[float(b.l),float(b.h)],worst_native_pair=list(map(int,worst)),
                 largest_chord_over_initial_path=[rlo,rhi],positive_squared_excess=[float(g.l.max()),float(g.h.max())],
                 former_pair_ratio=[float((d[15,33]/paths[15,33]).l),float((d[15,33]/paths[15,33]).h)])
        yy,nn,tt,gg,native=native_fields(source,a,float(b.mid()),len(source[0][0])//4)
        for key,field in [('position',yy),('normal',nn),('tangents',tt),('metric',gg)]:fields[f'{key}_{idx}']=field
        row['native_midpoint_geometry']=native
        yaw_sweep=[]
        for angle in op['physical_yaws']:
            Z,Nc=v.cap_sites(n,Q(1),1.10,1.,0.,.83,angle)
            yaw_sweep.append(dict(yaw=angle,**pull_windows(Y,Z,cross)))
        row['cap_pose_windows']=yaw_sweep;doc['cases'].append(row);flush()
    p=args.out/'changed-real-native-shoulders.npz';np.savez_compressed(p,**fields)
    doc.update(status='complete',source_radial_rows=len(source[0]),source_angles=len(source[0][0]),field=v.f.donor.digest(p));flush()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for name in ['input','out','config']:cli.add_argument('--'+name,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
