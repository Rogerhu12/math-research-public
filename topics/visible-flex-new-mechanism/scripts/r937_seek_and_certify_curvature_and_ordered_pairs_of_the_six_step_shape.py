"""Search the accepted R937 moving surface for real ordered sphere and curvature constraints.

The search is finite; a rejection requires an interval replay on the canonical C² reconstruction.
Its two fixed endpoints give D²>=3233/400 independently of any mesh.
"""
import argparse
import hashlib
import json
from bisect import bisect_right
from functools import lru_cache
from fractions import Fraction as Q
from math import comb
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from r937_directed_projection_of_the_entire_actual_six_step_surface import (
    Actual,PORT,B,T,END,W,START,ZERO,ONE,add,mul,sub,times,unit,cut,radial_polys,
    controls,interval,interval_jets,pointder,wave,meridian,window,cross,TOP)
from r937_directed_two_open_collars_and_frozen_target import source
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import bend
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import J
from r937_terminal_strip_as_six_physical_boundary_values import EndCap,rate,CUT
from r937_entire_spatial_pairs_for_six_accepted_full_rotation_steps import exact,six
from r937_repair_the_actual_bvp_contact_and_curvature import read_current
from r937_continue_real_contact_and_fold_with_time_eliminated import recover,LongJoin
from r937_curvature_and_two_ordered_contact_derivatives import Shape

TAU2=Q(29097,4000000)
PORTS=(PORT,B,Q(1,640))
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def derivative(p):
    return tuple(pointder(p)) or ZERO


def bernstein_value(c,u):
    d=len(c)-1
    return sum(z*comb(d,i)*u**i*(1-u)**(d-i) for i,z in enumerate(c))


def evaluate_exact(p,u):
    v=Q(0)
    for a in p[::-1]:v=v*u+a
    return v


class Field:
    def __init__(self,st,q,knots,modes):
        self.end=EndCap(24);self.registered=Shape(LongJoin(st,self.end,.785),7,3,q)
        self.model=Actual(st,q,knots,modes,self.end)
        self.edges=sorted(self.model.edges)
        self.harmonics=sorted(set(m for _,m,_,_ in self.model.source)|set(self.model.modes))
        x=tuple(map(exact,self.end.w));v,d=rate(self.end.w);v[0]=0.;d[0]=0.
        v=tuple(map(exact,v));d=tuple(map(exact,d));self.splines=[]
        z=Q(0)
        for i,(l,r) in enumerate(zip(x[:-1],x[1:],strict=True)):
            h=r-l;co=(v[i],v[i]+h*d[i]/3,v[i+1]-h*d[i+1]/3,v[i+1])
            prim=[z]
            for y in co:prim.append(prim[-1]+h*y/4)
            z=prim[-1];self.splines.append((l,r,tuple(prim),co,tuple(3*(b-a)/h for a,b in zip(co[:-1],co[1:],strict=True))))
        self.edge=(z,v[-1],d[-1])

    def slab(self,t):
        return min(len(self.edges)-2,bisect_right(self.edges,t)-1)

    @lru_cache(None)
    def polynomials(self,i):
        a,b=self.edges[i:i+2];M=self.model
        radial,bs=radial_polys(a,b,M.knots)
        gate=sub(ONE,cut(unit((a,b-a),M.left,M.right)))
        A={};E={}
        for name,j,k,c in M.source:
            key=(j,k);r=radial(name)
            if r!=ZERO:A[key]=add(A.get(key,ZERO),times(r,c))
        for i0,rs in enumerate(M.q):
            r=bs(i0+3,3)
            if r==ZERO:continue
            for j,row in zip(M.modes,rs,strict=True):
                for k,c in enumerate(row):
                    if c:E[j,k]=add(E.get((j,k),ZERO),times(r,c))
        data={}
        for j in self.harmonics:
            for k in range(3):
                o=mul(A.get((j,k),ZERO),gate);p=E.get((j,k),ZERO)
                pair=[]
                for ratio in (Q(1),Q(7,100)/exact(.07)):
                    p0=add(times(o,ratio),p);p1=times(derivative(p0),1/(b-a));p2=times(derivative(p1),1/(b-a))
                    pair.append((p0,p1,p2))
                data[j,k]=pair
        return data

    def surplus(self,w):
        if w<=W:return (Q(0),)*3
        z,v,d=self.edge
        if w>=2*W:
            e=w-2*W
            return z+e*v+d*e**2/2,v+d*e,d
        for l,r,pos,v,d in self.splines:
            if l<=w<=r:return tuple(bernstein_value(co,(w-l)/(r-l)) for co in (pos,v,d))
        raise ValueError('missing full speed cell')

    @lru_cache(maxsize=512)
    def directed(self,t,p):
        patch='return' if t>=T else 'bridge'
        y=source(patch,(t,t,p,p),(),(),PORTS)
        w=(END-t)/(END-T)
        if patch=='return' and W<w<3*W:
            tt,pp=interval_jets((t,t,p,p));rho,_,ww=meridian(tt);sn,cs=pp.sincos()
            z,v,d=self.surplus(w);r=rho+ww.chain(interval(z),interval(v),interval(d))
            sheet=bend(r*cs,r*sn,J(TOP),PORTS[1],PORTS[2])
            chi=1-window((ww-2*W)/W)
            from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import Jet
            orig=[Jet([u[k] for u in y]) for k in range(3)]
            y=list(map(list,zip(*[(a+chi*(b-a)).d for a,b in zip(orig,sheet,strict=True)],strict=True)))
        i=self.slab(t);a,b=self.edges[i:i+2];u=(t-a)/(b-a)
        P=self.polynomials(i)
        for j in self.harmonics:
            if j==0:tr=(interval(1),interval(0),interval(0))
            else:
                c,s=wave(p,p,abs(j));h,hp=(s,abs(j)*c) if j<0 else (c,-j*s)
                tr=(h,hp,-j*j*h)
            for k in range(3):
                vv=[interval([min(w0,w1),max(w0,w1)]) for w0,w1 in (
                    (evaluate_exact(x,u),evaluate_exact(z,u)) for x,z in zip(*P[j,k],strict=True))]
                for n,(dt,dp) in enumerate(ORDERS):y[n][k]+=vv[dt]*tr[dp]
        return y

    def survey(self,orders,na):
        p=[Q(2*i+1,2*na) for i in range(na)];ang=2*np.pi*np.array(p,dtype=float)
        harm={}
        for j in self.harmonics:
            x=abs(j)*ang
            harm[j]=tuple(abs(j)**d*(np.sin(x+d*np.pi/2) if j<0 else np.cos(x+d*np.pi/2)) for d in range(3))
        targets=[];points=[];normals=[];curvs=[];directions=[];self.full_surface=[]
        last=None;comparison=[]
        for i,(a,b) in enumerate(zip(self.edges[:-1],self.edges[1:],strict=True)):
            t=[a+(b-a)*Q(j,orders) for j in range(orders)]
            if i==len(self.edges)-2:t.append(b)
            keep=[]
            for ti in t:
                if last is None or float(ti)>last+1e-13:keep.append(ti);last=float(ti)
            if not keep:continue
            t=keep;tf=np.array(t,dtype=float);u=np.array([(x-a)/(b-a) for x in t],dtype=float)
            tt,aa=np.meshgrid(tf,ang,indexing='ij');y=self.end.field(tt,aa)
            data=self.polynomials(i)
            for (j,k),(raw,_) in data.items():
                for n,(dt,dp) in enumerate(ORDERS):
                    co=[float(z) for z in controls(raw[dt],len(raw[dt])-1)]
                    y[:,:,n,k]+=bernstein_value(co,u)[:,None]*harm[j][dp]
            if (i%11)==0 and len(t)>1:
                row,col=len(t)//2,na//4
                yy=self.registered.field(tt[row:row+1,col:col+1],aa[row:row+1,col:col+1])[0,0]
                comparison.append(float(np.max(abs(y[row,col]-yy)/(1+abs(yy)))))
            ar=y.reshape(-1,6,3);X=ar[:,1:3];g=X@X.swapaxes(1,2)
            A=np.cross(X[:,0],X[:,1]);A/=np.linalg.norm(A,axis=1)[:,None]
            H=ar[:,[3,4,4,5]].reshape(-1,2,2,3);II=np.einsum('nijc,nc->nij',H,A)
            L=np.linalg.cholesky(g);K=np.linalg.solve(L,II);K=np.linalg.solve(L,K.swapaxes(1,2)).swapaxes(1,2)
            kv,ev=np.linalg.eigh((K+K.swapaxes(1,2))/2)
            who=np.argmax(abs(kv),axis=1);idx=np.arange(len(kv))
            vv=np.linalg.solve(L.swapaxes(1,2),ev)[idx,:,who]
            if not np.isfinite(np.c_[ar.reshape(-1,18),kv,vv]).all():raise ArithmeticError('nonfinite actual six')
            targets.extend((t0,p0) for t0 in t for p0 in p)
            points.append(ar[:,0]);normals.append(A);curvs.append(kv[idx,who]);directions.append(vv)
            self.full_surface.append(ar)
        if not comparison or max(comparison)>2e-7:raise ArithmeticError('registered six replay mismatch '+str(comparison))
        return targets,*map(np.concatenate,(points,normals,curvs,directions)),max(comparison)


def norm2(v):return sum(a.sq() for a in v)
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def interval_dict(i):return [str(i.lo),str(i.hi)]


def replay_curvature(field,label,d):
    y=field.directed(*label);a,b=map(exact,d);U,V=y[1:3];N=cross(U,V)
    P=[a*x+b*z for x,z in zip(U,V,strict=True)]
    Z=[a*a*x+2*a*b*z+b*b*f for x,z,f in zip(*y[3:],strict=True)]
    x=TAU2*dot(N,Z).sq()/(norm2(N)*norm2(P).sq())
    return dict(label=list(map(str,label)),tangent=list(map(str,(a,b))),tau2_kappa2=interval_dict(x),reject=x.lo>1)


def replay_pair(field,p,q,side):
    Y=field.directed(*p);Z=field.directed(*q);N=cross(Y[1],Y[2])
    D=[Z[0][k]*(side if k==2 else 1)-Y[0][k] for k in range(3)]
    zn=dot(N,D);v=4*TAU2*zn.sq()-norm2(N)*norm2(D).sq()
    return dict(source=list(map(str,p)),target=list(map(str,q)),reflected=int(side),
                sign=1 if zn.lo>0 else -1 if zn.hi<0 else None,test=interval_dict(v),
                reject=bool(v.lo>0 and norm2(D).lo>0 and norm2(N).lo>0))


def main():
    ap=argparse.ArgumentParser()
    for s in ('original','parent','selected','out'):ap.add_argument(s,type=Path)
    ap.add_argument('--correct',action='store_true')
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    st,_=read_current(a.original);_,knots,modes,_,_=recover(a.parent);q,ident=six(a.selected,knots,modes)
    field=Field(st,q,knots,modes);labels,X,N,k,v,err=field.survey(12,128);r=float(TAU2)**.5
    ky=np.argsort(abs(k))[::-1];keep=[];seen=set()
    for j in ky:
        key=(field.slab(labels[j][0]),int(labels[j][1]*16))
        if key in seen:continue
        seen.add(key);keep.append(j)
        if len(keep)==20:break
    out=dict(origin=ident,material_radius_squared_floor=str(TAU2),survey_sites=len(k),
             maximum_fractional_six_difference=err,finite_maximum_curvature_times_radius=float(max(abs(k))*r),
             curvature=[],pairs=[],selected_sites=[dict(t=str(labels[j][0]),turn=str(labels[j][1]),
                 principal=float(k[j]),material_direction=v[j].tolist()) for j in keep])
    def save():
        (a.out/'summary.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    out['complete']=False;save()
    for j in keep:
        try:out['curvature'].append(replay_curvature(field,labels[j],v[j]))
        except ArithmeticError as exc:
            out['curvature'].append(dict(label=list(map(str,labels[j])),unresolved=str(exc),reject=False))
        save()
    src=X;ii=np.arange(len(X))
    for side in (1,-1):
        dst=X*np.array([1,1,side]);tree=cKDTree(dst)
        for s in (-1,1):
            _,js=tree.query(src+s*r*N,k=2)
            jj=js[ii,((side==1)&(js[:,0]==ii)).astype(int)]
            D=dst[jj]-src;d2=np.einsum('ij,ij->i',D,D)
            mask=d2>1e-14
            score=np.full(len(X),-np.inf);score[mask]=2*s*r*np.einsum('ij,ij->i',N[mask],D[mask])/d2[mask]-1
            last=set();out['finite_best_pair_'+str((side,s))]=float(np.max(score))
            for j in np.argsort(score)[::-1]:
                if not np.isfinite(score[j]):break
                key=(field.slab(labels[j][0]),int(labels[j][1]*12))
                if key in last:continue
                last.add(key)
                try:out['pairs'].append(replay_pair(field,labels[j],labels[jj[j]],side))
                except ArithmeticError as exc:
                    out['pairs'].append(dict(source=list(map(str,labels[j])),target=list(map(str,labels[jj[j]])),
                                             reflected=side,unresolved=str(exc),reject=False))
                save()
                if len(last)==8:break
    out['canonical_six_step_state_fails_required_reach']=any(v['reject'] for v in out['curvature']+out['pairs'])
    out['entire_moving_to_moving_reach_verified']=False;out['complete']=True
    msg=json.dumps(out,separators=(',',':'));(a.out/'summary.json').write_text(msg+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('curvature','pairs')},separators=(',',':')),flush=True)
    if a.correct:
        from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import correct
        correct(field,labels,np.concatenate(field.full_surface),a.out)


if __name__=='__main__':main()
