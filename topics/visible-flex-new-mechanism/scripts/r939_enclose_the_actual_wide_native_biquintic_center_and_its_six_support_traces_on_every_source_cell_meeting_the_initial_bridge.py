"""Outward enclosures of the archived native Hermite surface used in the actual center bridge.

Its nodal derivative array defines a real periodic biquintic. A physical height and
normal angle select values from boxes in the entire native chart. All algebraic
endpoints use the original directed interval library. atan2 proposes the angular
bin only. The two signed cross products against Arb sector boundaries prove it.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r938_enclose_the_actual_wide_waist_normal_strip_in_six_material_body_fields as ar
import r939_rotate_the_whole_upper_wide_center_donor_and_fit_positive_horizontal_sections_to_the_two_true_principal_curvatures_area_and_registered_metric as yaw

I=ar.I


def stack(v,axis=0):
    return I(np.stack([p.l for p in v],axis=axis),np.stack([p.h for p in v],axis=axis))


def controls(A,B,span):
    """Quintic Bernstein coefficients from the two values and their normalized two-jets."""
    x,t,k=A;y,v,a=B
    return stack([x,x+span*t/5,x+span*t*2/5+span.sq()*k/20,
                  y-span*v*2/5+span.sq()*a/20,y-span*v/5,y])


def halfway(field):
    row=field;left=[row[0]];right=[row[-1]]
    for _ in range(len(field.l)-1):
        row=(row[:-1]+row[1:])*.5;left.append(row[0]);right.append(row[-1])
    return stack(left),stack(right[::-1])


def split_angular(a):
    b=I(a.l.swapaxes(0,1),a.h.swapaxes(0,1))
    return [I(x.l.swapaxes(0,1),x.h.swapaxes(0,1)) for x in halfway(b)]


def controls2(w,i,j):
    du=I(w.du);ds=I(w.grid[i+1])-I(w.grid[i])
    ref=I(w.table[i,j,0,0])
    radial=[]
    for end in (0,1):
        orders=[]
        for k in range(3):
            h=[[],[]]
            for d in (0,1):
                nodes=w.table[i+end,(j+d)%w.count,k]
                for a in range(3):
                    q=I(nodes[:,a])
                    h[d].append(q-ref if k==0 and a==0 else q)
            orders.append(controls(h[0],h[1],du))
        radial.append(orders)
    return controls(*radial,ds),ref,ds,du


def hull(a):
    return I(a.l.min(axis=(0,1)),a.h.max(axis=(0,1)))


def surface(c,ref,ds,du):
    def rows(a,s):
        return (len(a.l)-1)*(a[1:]-a[:-1])/s
    def cols(a,s):
        return (a.l.shape[1]-1)*(a[:,1:]-a[:,:-1])/s
    t=rows(c,ds);u=cols(c,du)
    return hull(c)+ref,hull(t),hull(u),hull(rows(t,ds)),hull(cols(t,du)),hull(cols(u,du))


def actual(W,r):
    X,T,U,A,M,C=W;raw=ar.cross(U,T);area=ar.length(raw);N=raw/area[...,None]
    nh=(N[...,0].sq()+N[...,1].sq()).sqrt()
    n=N[...,:2]/nh[...,None];tx=-n[...,1];ty=n[...,0]
    def tangent(v):return v[...,0]*tx+v[...,1]*ty
    def normal(v):return v[...,0]*n[...,0]+v[...,1]*n[...,1]
    def normder(v):return (v-N*ar.dot(N,v)[...,None])/area[...,None]
    nt=normder(ar.cross(M,T)+ar.cross(U,A));nu=normder(ar.cross(C,T)+ar.cross(U,M))
    X=X-r*N;T=T-r*nt;U=U-r*nu
    pt=tangent(nt)/nh;pu=tangent(nu)/nh
    zt=T[...,2];zu=U[...,2];j=zt*pu-zu*pt
    p=-N[...,2]/nh
    dt=-nt[...,2]/nh+N[...,2]*normal(nt)/nh.sq()
    du=-nu[...,2]/nh+N[...,2]*normal(nu)/nh.sq()
    k=(pu*dt-pt*du)/j;b=(zt*du-zu*dt)/j
    rho=(zt*tangent(U)-zu*tangent(T))/j
    h=normal(X)
    return (X[...,2],n,zt,j),stack((h,p,k,tangent(X),b,rho),axis=-1)


class Sectors:
    def __init__(self,count):
        self.count=count
        angles=[2*arb.pi()*j/count for j in range(count)]
        for name,op in [('co',arb.cos),('si',arb.sin)]:
            v=[ar.arbI(op(t)) for t in angles]
            setattr(self,name,I(np.asarray([p.l for p in v]),np.asarray([p.h for p in v])))
    def enclosure(self,n):
        N=self.count
        guess=np.floor(np.arctan2(n.mid()[...,1],n.mid()[...,0])*N/(2*np.pi)).astype(int)
        a=np.ones_like(guess);b=a.copy()
        for k in (1,2,4,8,16,32,64,128,256):
            i=(guess-a)%N;j=(guess+1+b)%N
            L=self.co[i]*n[...,1]-self.si[i]*n[...,0]
            R=n[...,0]*self.si[j]-n[...,1]*self.co[j]
            good=(L.l>0)&(R.l>0)
            if np.all(good):break
            a=np.where(L.l<=0,2*k,a);b=np.where(R.l<=0,2*k,b)
        else:raise ArithmeticError('Could not certify a normal arc')
        if np.any(a+b+1>=N//2):raise ArithmeticError('Normal sector is not convex')
        return guess-a,guess+b


def digest(f):
    with f.open('rb') as h:return dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.file_digest(h,'sha256').hexdigest())


def main(args,cfg):
    start=time.perf_counter();ctx.prec=112;wpar=cfg['directed_native']
    n=yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
    World=yaw.receiver.old.ports.world.Wide
    wide=World(n,2);R=I(.30)
    # Physical heights include the left cut, both sides of its stopping front,
    # and its held section, and are exact binary64 values in this table.
    archive=yaw.outer.before.Archive(args.input/'enlarged_return')
    family=archive.summary['families'][2];frame=next(v for v in family['frames'] if v['time']==0.)
    knots=archive.member(frame['mirror_curve'])['z']
    zl=float(knots[0]);zr=float(knots[-1]);params=family['parameters']
    stop=min(params['stop'],.50*(zr-(params['H0']-1.10*.69)),.15*(zr-zl))
    ze=np.linspace(ar.DOWN(zl-2e-7),ar.UP(zl+.5*stop+2e-7),wpar['height_cells']+1)
    nz=len(ze)-1;na=wpar['angle_cells'];angular=Sectors(na)
    low=np.full((nz,na,6),np.inf);high=np.full_like(low,-np.inf)
    count=np.zeros((nz,na),dtype=np.int64)
    summary=dict(source_radial_intervals=len(wide.grid)-1,source_angular_intervals=wide.count,
                 physical_table=[nz,na],height_ends=ze[[0,-1]].tolist(),r=.30,processed_cells=0,
                 relevant_subcells=0,positive_height_speed=None,positive_height_angle_jacobian=None,
                 ring_enclosure=[],center_curvature_lower=None)
    native_step=(na+wide.count-1)//wide.count
    far=0;min_speed=np.inf;min_j=np.inf;min_k=np.inf
    def write():
        summary['seconds']=time.perf_counter()-start
        (args.out/'summary.json').write_text(json.dumps(summary,allow_nan=False)+'\n')
    for i in range(len(wide.grid)-1):
        zlo=np.inf;zhi=-np.inf;endlo=np.inf;endhi=-np.inf
        for first in range(0,wide.count,wpar['batch']):
            js=np.arange(first,min(first+wpar['batch'],wide.count))
            c,ref,ds,du=controls2(wide,i,js)
            W=surface(c,ref,ds,du)
            # Do not discard a material interval until its complete center
            # height range misses every requested physical height.
            N0=ar.cross(W[2],W[1]);Z=W[0][...,2]-R*N0[...,2]/ar.length(N0)
            zlo=min(zlo,float(Z.l.min()));zhi=max(zhi,float(Z.h.max()))
            include=(Z.h>=ze[0])&(Z.l<=ze[-1])
            if i in (0,len(wide.grid)-2):
                side=0 if i==0 else -1
                top=I(c.l[side:side+1],c.h[side:side+1]) if side==0 else c[-1:]
                tangent=(5*(c[1]-c[0])/ds) if side==0 else (5*(c[-1]-c[-2])/ds)
                xx=hull(top)+ref
                tu=hull((top[:,1:]-top[:,:-1])*5/du)
                tt=I(tangent.l.min(axis=0),tangent.h.max(axis=0))
                ns=ar.cross(tu,tt);zz=xx[...,2]-R*ns[...,2]/ar.length(ns)
                endlo=min(endlo,float(zz.l.min()));endhi=max(endhi,float(zz.h.max()))
            if not include.any():continue
            c=c[:,:,include,:];ref=ref[include];js=js[include]
            pieces=[c]
            for _ in range(wpar['radial_bisections']):
                pieces=[q for p in pieces for q in halfway(p)]
            nr=len(pieces)
            for _ in range(wpar['angular_bisections']):
                pieces=[q for p in pieces for q in split_angular(p)]
            for sub in pieces:
                (z,nh,zs,jac),h=actual(surface(sub,ref,ds/nr,du/(len(pieces)//nr)),R)
                use=(z.h>=ze[0])&(z.l<=ze[-1])
                if not use.any():continue
                summary['relevant_subcells']+=int(use.sum())
                z=z[use];h=h[use];nh=nh[use]
                min_speed=min(min_speed,float(zs.l[use].min()))
                min_j=min(min_j,float(jac.l[use].min()))
                if min_speed<=0 or min_j<=0 or h[...,5].l.min()<=0:
                    summary['unresolved']=dict(source_i=i,source_j=int(js[use][np.argmin(h[...,5].l)]),
                         speed=min_speed,jacobian=min_j,rho=float(h[...,5].l.min()),
                         rho_upper=float(h[...,5].h[np.argmin(h[...,5].l)]))
                    write();raise ArithmeticError('A native support box needs more refinement: '+str(summary['unresolved']))
                aa,bb=angular.enclosure(nh);left=np.maximum(0,np.searchsorted(ze,z.l,side='left')-1)
                right=np.minimum(nz-1,np.searchsorted(ze,z.h,side='right')-1)
                # A continuous lift close to the old material angle proves winding +1.
                center=(js[use]*na)//wide.count
                diff=(aa-center+na//2)%na-na//2
                far=max(far,int(max(abs(diff-native_step-1).max(),abs(diff+bb-aa+1).max())))
                if far>=na//2-2:raise ArithmeticError('Native normal winding needs an independent reference frame')
                h1=h[...,1];a=(I(1)+h1.sq()).sqrt()
                # Rank-one positive part only improves the center lower curvature.
                min_k=min(min_k,float(np.minimum(0,-(h[...,2]/(a*a*a)).h).min()))
                for delta in range(int((right-left).max())+1):
                    good=left+delta<=right
                    for angle in range(int((bb-aa).max())+1):
                        keep=good&(aa+angle<=bb)
                        if not keep.any():continue
                        indices=(left[keep]+delta,(aa[keep]+angle)%na)
                        np.minimum.at(low,indices,h.l[keep]);np.maximum.at(high,indices,h.h[keep])
                        np.add.at(count,indices,1)
        summary['processed_cells']+=wide.count;summary['ring_enclosure'].append([float(wide.grid[i]),float(wide.grid[i+1]),zlo,zhi])
        if i in (0,len(wide.grid)-2):
            summary.setdefault('two_true_grid_boundaries',[]).append([endlo,endhi])
        write()
    if np.any(count==0) or not (summary['two_true_grid_boundaries'][0][1]<ze[0] and summary['two_true_grid_boundaries'][1][0]>ze[-1]):
        raise ArithmeticError('Source does not enclose both ends of all requested physical cuts')
    f=args.out/'directed-native-center-support.npz';np.savez_compressed(f,z_edges=ze,lower=low,upper=high,count=count)
    summary.update(status='complete',native_file=digest(f),positive_height_speed=min_speed,
                   positive_height_angle_jacobian=min_j,center_curvature_lower=min_k,
                   actual_h6_global=[low.reshape(-1,6).min(axis=0).tolist(),high.reshape(-1,6).max(axis=0).tolist()],
                   normal_winding_sector_deviation=far,coverage_counts=[int(count.min()),int(count.max())])
    write()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for name in ('config','input','out'):cli.add_argument('--'+name,type=Path,required=True)
    a=cli.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
