"""Bound whole material displacement from a finite equivariant cover, with integer rounding."""
from fractions import Fraction
from pathlib import Path
import json
from hashlib import sha256
import math
import sys

import numpy as np
import r940_install_nonzero_common_gaussian_curvature_disks_with_moving_real_principal_frames_on_both_hu_caps as core

S = 1 << 27
p = (-3797955, -295763, -105386)
pd = 10**8
R = (27*S)//100
hard_bound = Fraction(1351295,10**6)
e_ticks = 5  # Euclidean uncertainty at each soft endpoint, including rounding.


def ceildiv(a,b):
    return -(-a//b)


def upnorm(row):
    x=sum(int(v)**2 for v in row)
    a=math.isqrt(x)
    return a+(a*a<x)


def rotation():
    a,b,c=p
    C=np.array([[0,-c,b],[c,0,-a],[-b,a,0]],object)
    ss=sum(q*q for q in p);den=pd*pd+ss
    A=(pd*pd-ss)*np.eye(3,dtype=object)+2*np.outer(np.array(p,object),p)+2*pd*C
    if not np.array_equal(A@A.T,den*den*np.eye(3,dtype=object)):
        raise ArithmeticError('Rodrigues numerator lost orthogonality')
    return A,den


def triangles(n,m):
    j=np.arange(m);a=np.arange(n-1)[:,None]*m+j;b=a-j+(j+1)%m
    mid=np.concatenate([np.stack((a,b,b+m),axis=-1).reshape(-1,3),
                        np.stack((a,b+m,a+m),axis=-1).reshape(-1,3)])
    # A fan from a genuine first-ring mark avoids inventing a physical pole.
    return np.vstack((mid,np.array([(0,i,i+1) for i in range(1,m-1)])))


def rim_band(row):
    # Join the outer polygon to the true circular rim by horizontal radial
    # projection. The signed crossing count checks its winding, even if local
    # longitude reverses. The physical hard annulus supplies the rest.
    def to_rim(q):
        x,y,z=map(int,q);l=math.isqrt(x*x+y*y)
        radial=max(abs(100*l-106*S),abs(100*(l+1)-106*S))
        return ceildiv(radial,100)+ceildiv(abs(200*z-63*S),200)
    h=winding=0
    for a,b in zip(row,np.roll(row,-1,axis=0)):
        ax,ay=map(int,a[:2]);bx,by=map(int,b[:2]);cross=ax*by-ay*bx
        if ay<=0<by and cross>0:winding+=1
        if by<=0<ay and cross<0:winding-=1
        edge=upnorm(b-a)
        if math.isqrt(ax*ax+ay*ay)<=edge:raise ArithmeticError('rim projection may meet its axis')
        h=max(h,max(to_rim(a),to_rim(b))+ceildiv(edge,2))
    if abs(winding)!=1:raise ArithmeticError(('wrong initial rim winding',winding))
    return h,winding


def prepare_cover(X,Y):
    n,m,_=X.shape
    faces=triangles(n,m)
    A,den=rotation();xx=X.reshape(-1,3);yy=Y.reshape(-1,3)
    diff=xx.astype(object)@A.T-yy.astype(object)*den
    M=np.array([ceildiv(upnorm(v),den) for v in diff],np.int64)
    norm=np.array([math.isqrt(sum(int(k)**2 for k in q)) for q in xx],np.int64)
    D=np.zeros(len(faces),np.int64)
    for a,b in ((0,1),(1,2),(0,2)):
        v=xx[faces[:,a]]-xx[faces[:,b]]
        # Every accepted input coordinate is <4. Row differences are squared
        # with Python integers so no 64-bit product can wrap.
        D=np.maximum(D,np.fromiter((upnorm(row) for row in v),np.int64))
    return faces,D,M[faces].max(1),norm[faces].min(1),rim_band(X[-1])


def second_order(d):
    # All dimensionless factors use one-sided integer rounding.
    U=1<<30;V2=ceildiv(d*d,3)
    if V2>=R*R:return None
    v=ceildiv(V2,R+math.isqrt(R*R-V2))
    if d+v>=2*R:return None
    den=4*R*R-(d+v)**2
    c2=ceildiv(U*1000002**2*4*R*R,10**12*den)
    g=((U*10**6)*(24*R*R-d*d))//(1000002*24*R*R)
    g2=g*g//U
    square=ceildiv(c2*v*v+(c2-g2)*V2,U)
    a=math.isqrt(square)
    return v+a+(a*a<square)


def cover(data,eta=0):
    faces,D,M,norm,(br,winding)=data
    H=ceildiv(hard_bound.numerator*2*upnorm(p)*S,hard_bound.denominator*pd)
    allowance=e_ticks+eta
    def intrinsic(h):
        if h>=R:return None
        below=math.isqrt(R*R-h*h)
        return ceildiv(2000002*R*h,10**6*below) if below else None
    bd=intrinsic(br+allowance)
    if bd is None:return dict(valid=False,rim_strip_radius=(br+allowance)/S)
    upper=H+bd;worst=('hard/rim',);hmax=br+allowance
    surplus=R;best_first=upper
    for i,(dd,mm,nn) in enumerate(zip(D,M,norm)):
        dd,mm,nn=int(dd),int(mm),int(nn)
        hn=ceildiv(577351*dd,10**6)
        d=dd+2*allowance
        h=ceildiv(577351*d,10**6)
        hmax=max(h,hmax);surplus=min(surplus,nn-hn-allowance-h)
        first=intrinsic(h)
        if first is None:return dict(valid=False,face=int(i),h=h/S)
        second=second_order(d)
        price=first if second is None else min(second,first)
        u=mm+2*allowance+price
        best_first=max(best_first,mm+2*allowance+first)
        if u>upper:upper=u;worst=('soft',i,faces[i].tolist(),h/S,mm/S,price/S)
    return dict(valid=True,upper_ticks=int(upper),tick_denominator=S,upper=int(upper)/S,
                first_order_upper=best_first/S,proper_on_soft_vertices=int(max(M))/S,
                maximum_cover_radius=hmax/S,face=worst,noncentral_soft_radial_surplus=surplus/S,
                ring_winding=winding,rim_strip_radius=(br+allowance)/S,cap_triangles=len(faces),
                independent_endpoint_drift=eta/S,strict_goal_exclusion=100*int(upper)<81*S)


def real_chord_debt(X,Y):
    from scipy.spatial import cKDTree
    n,m,_=X.shape
    ids=(np.arange(0,n,max(1,n//33))[:,None]*m+np.arange(0,m,max(1,m//80))[None,:]).ravel()
    xx=X.reshape(-1,3)[ids]
    yy=Y.reshape(-1,3)[ids]
    xx=np.vstack((xx,-xx))
    yy=np.vstack((yy,-yy))
    found=[]
    for label,A,B in [('initial short',xx,yy),('terminal short',yy,xx)]:
        aa=A/S;bb=B/S
        pairs=cKDTree(aa).query_pairs(.49,output_type='ndarray')
        if not len(pairs):continue
        for block in np.array_split(pairs,max(1,math.ceil(len(pairs)/160000))):
            i,j=block.T
            d=np.linalg.norm(aa[i]-aa[j],axis=1);e=np.linalg.norm(bb[i]-bb[j],axis=1)
            q=e-2*.27*np.arcsin(np.minimum(1,d/(2*.27)))
            for k in np.argpartition(q,-min(6,len(q)))[-6:]:
                i,j=map(int,block[k]);diff=A[i]-A[j];long=B[i]-B[j]
                u=upnorm(diff)+2*e_ticks;l=math.isqrt(sum(int(v)**2 for v in long))-2*e_ticks
                def fails(eta):
                    # A hypothetical thick common-metric movie implies
                    # u+2eta >= 2R sin(min(3/2,(l-2eta)/(2*kappa*R))).
                    s=min(Fraction(3,2),Fraction((l-2*eta)*10**6,2*1000002*R))
                    if s<=0:return False
                    return u+2*eta<2*R*(s-s**3/6+s**5/120-s**7/5040)
                if not fails(0):continue
                lo=0;hi=S
                while hi-lo>1:
                    mid=(lo+hi)//2
                    if fails(mid):lo=mid
                    else:hi=mid
                found.append((lo,dict(short_time=label,short_upper_ticks=u,long_lower_ticks=l,
                       material_ids=[[int(ids[k%len(ids)]),k>=len(ids)] for k in (i,j)],
                       one_endpoint_travel_strictly_exceeds_ticks=lo,travel=lo/S)))
    return max(found,key=lambda x:x[0])[1] if found else None


def endpoints(c,folder,make,saved,n,m):
    actual,_,disks,_=core.restore(c,folder,make)
    kp=next(folder.rglob('complete-nonzero-K-hu-cores-with-actual-moving-principal-axes-and-shared-metric.json'))
    rep=json.loads(kp.read_text());gains=rep['independent']
    if not all(len(q['sections']) and q['sections'][-1]['t']==1 for q in gains):
        raise ArithmeticError('the previous signed-curvature reconstruction was incomplete')
    def cost(v):
        vals=[max(s[k] for s in v['sections']) for k in ('gram','focal','ordinary','rim')]
        return max(vals[0]/2.4,vals[1]/3.6,vals[2]/3.6,vals[3]/1.1),sum(vals)
    best=min(range(len(gains)),key=lambda i:cost(gains[i]))
    rad=np.unique(np.r_[np.linspace(.00115,1.05935,n),np.asarray(c['Plate'].SPANS).ravel()])
    rad=rad[(rad>.001)&(rad<1.0599)]
    # Every center needed to place the actual old and new jet patches is present
    # in every batch. Duplicated rings are removed before assembling the mesh.
    mandatory=np.unique(np.r_[saved,core.reg.rad,[s['radius'] for s in disks]])
    mandatory=mandatory[(mandatory>.001)&(mandatory<1.05995)]
    all_sections=[]
    for t in (0.,1.):
        rings=[]
        for group in np.array_split(rad,max(1,math.ceil(len(rad)/44))):
            rr=np.unique(np.r_[mandatory,group]);z=actual(rr,m,193,t);y=z.copy()
            if np.any(gains[best]['controls']):
                cart=core.avg.repair.cartesian(rr,m)
                for s,model,g in zip(disks,rep['models'],gains[best]['controls']):
                    if not np.any(g):continue
                    ix,Z,D,a,phi=core.field(z,rr,m,cart,s,model,t)
                    y[:,ix]=core.trans.change(Z,D,a,*(phi@np.array(g)))
            out=y[0].reshape(len(rr),m,3)[core.avg.true_indices(rr,group)]
            if not np.isfinite(out).all() or np.max(abs(out))>=4:raise ArithmeticError('invalid endpoint input')
            rings.append(np.rint(out*S).astype(np.int64))
        all_sections.append(np.concatenate(rings))
    return all_sections[0],all_sections[1],rad,best


def run(c,parent,make,geometry,saved):
    out=c['out'];name='antipodal-dyadic-initial-mesh-and-terminal-labels'
    reports=[]
    for n,m in ((91,192),(153,320),(235,448)):
        X,Y,r,best=endpoints(c,parent,make,saved,n,m)
        archive=out/(name+'-%dx%d.npz'%(len(r),m))
        np.savez_compressed(archive,initial=X,terminal=Y,material_radii=r,
            angular_count=m,denominator=S,component_uncertainty=2./S,pose_numerator=p,pose_denominator=pd)
        xx=X.reshape(-1,3)[::max(1,X.size//45)]/S; yy=Y.reshape(-1,3)[::max(1,Y.size//45)]/S
        A,den=rotation();rot=np.asarray(A,float)/den
        measured=np.sum((xx@rot.T-yy)**2,axis=1)
        explicit,_=core.trans.poses.at(np.array(p)/pd,core.trans.poses.coefficients(xx,yy,1))
        if np.max(abs(measured-explicit))>2e-12:raise ArithmeticError('wrong rigid-component orientation')
        prepared=prepare_cover(X,Y)
        result=cover(prepared)
        debt=real_chord_debt(X,Y)
        # If the whole obstruction is strict, also price independently movable
        # labels using the identical map. Bisection is done only after success.
        drift=None
        if result.get('strict_goal_exclusion'):
            lo=0;hi=int(.08*S)
            for _ in range(6):
                mid=(lo+hi)//2;trial=cover(prepared,mid)
                if trial.get('strict_goal_exclusion') and trial['noncentral_soft_radial_surplus']>0:lo=mid
                else:hi=mid
            drift=cover(prepared,lo)
        reports.append(dict(radial=len(r),angular=m,selected_nonzero_K_parent=best,cover=result,drift=drift,chord=debt,coordinates=archive.name,
                            coordinate_sha256=sha256(archive.read_bytes()).hexdigest()))
        core.reg.save(out/(name+'.json'),reports)
        print('CLOSED HU MATERIAL UPPER FROM ONE EXACT POSE AND AN ONTO INITIAL COVER',reports[-1],flush=True)
        if drift and drift['independent_endpoint_drift']>.002:break


if __name__=='__main__':
    folder=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return core.plane.parent_law.ang.aligned.disks.actual.run(c,folder,continuation=run)
    core.plane.parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
