"""Correlate the true shifted initial Gram and all real time harmonics on two angular circles."""
import argparse
import copy
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import numpy as np


def module(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


C=module('3f95_short_waist_correlated_radial')
T,S,I=C.T,C.S,C.I


def check_threefold(c):
    m=(c.shape[1]-1)//2
    if np.any(c[:,0,:2]):raise ValueError('non-invariant constant planar term')
    for k in range(1,m+1):
        co,si=c[:,k],c[:,m+k]
        if k%3==0:
            if np.any(co[:,:2]) or np.any(si[:,:2]):raise ValueError('threefold planar channel')
        else:
            sg=1 if k%3==1 else -1
            if np.any(co[:,2]) or np.any(si[:,2]) or np.any(co[:,0]!=sg*si[:,1]) or np.any(co[:,1]!=-sg*si[:,0]):
                raise ValueError('missing true cyclic symmetry')


def bank(co,path,basefield):
    f=np.load(path);xs=f['x'];ks=np.asarray(f['time_modes']);literal=np.load(basefield)['c']
    if str(f['parent'])!=co.sha or xs.dtype!=np.float64 or xs.shape!=(2*len(ks),*literal.shape) or not np.all(np.isfinite(xs)):raise ValueError('unbound actual position')
    if not np.array_equal(ks,np.arange(1,len(ks)+1)*3):raise ValueError('missing true time modes')
    m=len(co.ks);nr=co.n+co.mult-2
    check_threefold(literal.reshape(nr,2*m+1,3))
    nodes=[Q(i,5) for i in range(6)]
    matrix=T.inv_q([[math.comb(5,j)*p**j*(1-p)**(5-j) for j in range(6)] for p in nodes])
    weights=[T.six_weights(j,matrix,co.n,co.mult) for j in range(co.n)]
    out=[]
    for x in xs:
        p=copy.copy(co);p.bez=[]
        xx=x.reshape(nr,2*m+1,3);check_threefold(xx)
        tensor=np.pad(xx,((3,3),(0,0),(0,0)))
        for i,W in enumerate(weights):
            l=i+(co.mult-1 if 2*i>=co.n else 0)
            A=T.stack([sum(T.rat(k)*I(v) for k,v in zip(r,tensor[l:l+6],strict=True)) for r in W])
            V=(A[1:]-A[:-1])*(5*co.n);B=(V[1:]-V[:-1])*(4*co.n);J=(B[1:]-B[:-1])*(3*co.n)
            p.bez.append(([A,V,B],[T.floorv(V),T.floorv(B),T.floorv(J)]))
        out.append(p)
    return out,ks,hashlib.sha256(xs.tobytes()).hexdigest()


def stack(q,axis=0):
    return I(np.stack([a.l for a in q],axis=axis),np.stack([a.h for a in q],axis=axis))


def restrict(q,nu):
    a,b,phi=q
    return a[:,:nu],b[:,:nu],[x[:,:nu] for x in phi]


def shift(x,shifts):
    n=x.l.shape[1];ix=(np.arange(n)[None,:]+shifts[:,None])%n
    return I(x.l[:,ix],x.h[:,ix])


def spectral(a,b,c):
    return ((a+c).square().sqrt()+((a-c).square()+4*b.square()).sqrt())/2


def combinations(values,weights):
    # Every add/multiply and the entrywise radius products in both dense BLAS contractions.
    p=values.l.shape[0];dims=values.l.shape[1:]
    lo=values.l.reshape(p,-1);hi=values.h.reshape(p,-1)
    a=(weights.l+weights.h)/2;b=(lo+hi)/2
    ar=S.D.up(np.maximum(weights.h-a,a-weights.l));br=S.D.up(np.maximum(hi-b,b-lo))
    mid=a@b;ab=np.abs(a)@np.abs(b)
    loss=np.abs(a)@br+ar@np.maximum(abs(lo),abs(hi))
    err=S.D.up((loss+ab)*float(p*2**-44)+loss+np.finfo(float).tiny)
    shape=(len(weights.l),*dims)
    return I(S.D.down(mid-err).reshape(shape),S.D.up(mid+err).reshape(shape))


def close(q,r):return [v+w for v,w in zip(q,r,strict=True)]


def body(ph,cn,sn,init):
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,Cc,Cv,Cvv=ph;ep=T.rat(S.eps)
    v=(rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Cv*cn)
    u=(8*ep*B*sn,r,-3*ep*Cc*sn)
    return close(v,init[1]),close(u,init[2])


def roll_into(q,sh):
    return [v[:,None,:]-shift(v,sh) for v in q]


def main():
    p=argparse.ArgumentParser()
    for k in ('field','temporal','out'):p.add_argument(k,type=Path)
    p.add_argument('--rad',type=int,default=1024);p.add_argument('--angular',type=int,default=768)
    p.add_argument('--upper-only',action='store_true');p.add_argument('--arc',type=int,default=65536);p.add_argument('--batch',type=int,default=3)
    p.add_argument('--rows',nargs='+',type=int);o=p.parse_args()
    co=T.Coeff(o.field,o.arc);C.exact_at(co.arc);family,ks,xsha=bank(co,o.temporal,o.field)
    n=o.angular;su=n//3
    if n%3 or n<=2*max(co.ks) or n<=4*max(ks):raise ValueError('insufficient periodic observations')
    amax=2*max(max(co.ks),4);tmax=2*max(max(co.ks),max(ks),4)
    fu=1-(S.D.PI*int(amax)/n).square()/2
    fh=1-(S.D.PI*int(tmax)/n).square()/2
    if min(fu.l,fh.l)<=0:raise ValueError('unpaid two angular Bernstein factors')
    root=S.F.Bound();table=restrict(C.table(n,co.ks),su)
    cn=C.trig(n,3,True)[:,:su];sn=C.trig(n,3,False)[:,:su]
    tt=stack([w for k in ks for w in [C.trig(n,int(k),True)[0,:su]-1,C.trig(n,int(k),False)[0,:su]]],axis=1)
    edges=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    eligible=list(range(4*(len(edges)-1)))
    rows=eligible if o.rows is None else sorted(set(o.rows))
    if any(l not in eligible for l in rows):raise ValueError('invalid original radial cell')
    high=0.;lower=0.;zero_lower=0.;most=None;max_initial=0.;npan=0
    for j,(upper,flat) in enumerate([(True,False),(False,False),(True,True),(False,True)]):
        for early in (True,False):
            tasks=[(i,edges[i],edges[i+1]) for i in range(len(edges)-1) if i+j*(len(edges)-1) in rows and (edges[i+1]<=S.d)==early]
            for start in range(0,len(tasks),o.batch):
                tile=tasks[start:start+o.batch];sub=[(l,h) for i,l,h in tile];mid=[((l+h)/2,(l+h)/2) for l,h in sub]
                pp=C.parts(root,sub,upper,flat,early);pm=C.parts(root,mid,upper,flat,early)
                ij=T.jets(co.params(sub,pp,upper,flat),table);im=T.jets(co.params(mid,pm,upper,flat),table)
                # Exact Parseval means over one true threefold period, using more than 2m/3 nodes.
                cen,em,gm=C.sheet(pm,cn,sn,im,im,False)
                dv,e,g=C.sheet(pp,cn,sn,ij,ij,True)
                wid=S.rows([T.rat((h-l)/2) for l,h in sub]);dr=I(-wid.h,wid.h)
                bg=[y+dr*dy for y,dy in zip(cen,dv)]
                dnorm=(e*g).sqrt()
                eps0=float(np.max((spectral(bg[0]/e,bg[1]/dnorm,bg[2]/g)/fu).h))
                if eps0>=1:raise ArithmeticError('singular initial metric lower')
                max_initial=max(max_initial,eps0)
                first=body(pp,cn,sn,ij);mfirst=body(pm,cn,sn,im)
                # The linear time contributions use only the first physical derivatives of each component.
                coeff=[];centers=[]
                for z in family:
                    a=T.jets(z.params(sub,pp,upper,flat),table);coeff.append(a[1:3])
                    if not o.upper_only:
                        b=T.jets(z.params(mid,pm,upper,flat),table);centers.append(b[1:3])
                def packed(js,vs):
                    V,U=vs
                    return stack([stack([2*S.dot(V,v),S.dot(V,u)+S.dot(U,v),2*S.dot(U,u),*v,*u]) for v,u in js])
                true_box=packed(coeff,first)
                if not o.upper_only:true_center=packed(centers,mfirst)
                def form(packet,bg0,ee,gg,sh,low=False):
                    ex=roll_into(bg0,sh);w=combinations(packet,tt[sh])
                    y=I(w.l.transpose(1,2,0,3),w.h.transpose(1,2,0,3))
                    lin=y[:3];v=y[3:6];u=y[6:9]
                    ee=ee[:,None,:];gg=gg[:,None,:];den=(ee*gg).sqrt()
                    a,b,c=[w+y+q for w,y,q in zip(ex,[lin[i] for i in range(3)],[S.norm2([v[i] for i in range(3)]),S.dot([v[i] for i in range(3)],[u[i] for i in range(3)]),S.norm2([u[i] for i in range(3)])],strict=True)]
                    if low:
                        zero=spectral(ex[0]/ee,ex[1]/den,ex[2]/gg)
                        true=spectral(a/ee,b/den,c/gg)
                        return float(np.max(zero.l)),float(np.max(true.l))
                    return float(np.max(spectral(a/ee,b/den,c/gg).h))
                up=0.
                for t0 in range(0,su,24):
                    sh=np.arange(t0,min(t0+24,su))
                    up=max(up,form(true_box,bg,e,g,sh))
                    # Restrict lower witnesses to the physical time interval [0, pi/3].
                    if not o.upper_only and sh[-1]<=n//6:
                        zr,lo=form(true_center,cen,em,gm,sh,True)
                        lower=max(lower,float((I(lo)/(1+I(eps0))).l));zero_lower=max(zero_lower,float((I(zr)/(1+I(eps0))).l))
                ub=float((I(up)/(fu*fh*(1-I(eps0)))).h)
                if ub>high:high=ub;most=[j,str(sub[0][0]),str(sub[-1][1])]
                npan+=len(tile)
        print('true time-tensor chart',j,npan,high,lower,zero_lower,flush=True)
    if npan!=len(rows):raise ArithmeticError('missing true original radial panel')
    out=dict(parent=co.sha,temporal=xsha,archive=hashlib.sha256(o.temporal.read_bytes()).hexdigest(),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      radial=o.rad,angular=n,charts=4,panels=npan,full_domain=o.rows is None,phase='[0,pi/3]',full_initial_relative_upper=high,
      full_initial_relative_lower=lower,zero_physical_lower=zero_lower,initial_relative_to_mean_upper=max_initial,bounds_cover=most)
    o.out.write_text(json.dumps(out));print(json.dumps(out),flush=True)


if __name__=='__main__':main()
