"""Mark-preserving latitude transport with exact rational density averages on alternating orthogonal axes."""
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
import numpy as np
from r938_positive_polynomial_area_coordinates_on_the_whole_material_sphere import AreaProfile,positive_data,derivative_table,rot,perp
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import SCALE,radial
from r938_two_dimensional_registered_material_charts_and_both_tangent_jets_of_the_actual_strong_sphere import constant,compose,prod,reciprocal,radial_cut
from r938_joint_positive_triangular_material_charts_and_cartesian_tangents_on_the_compact_strong_endpoint import CoupledCharts,matrix_chart,map_material


def unit_jets(M):
    v=M/SCALE[None,None,:]
    square=sum(prod(a,a) for a in np.moveaxis(v,2,0))
    length=np.sqrt(square[:,0]);inv=compose(square,1/length,-.5/length**3,.75/length**5)
    return np.stack([prod(inv,a) for a in np.moveaxis(v,2,0)],axis=-1)


def marked_rays(labels):
    distinct={}
    for axis,side,x,y in labels:
        raw=[Q(0)]*3;raw[axis]=Q(side)
        for j,v in zip((k for k in range(3) if k!=axis),(x,y),strict=True):raw[j]=Q(v)
        scale=max(map(abs,raw));key=tuple(v/scale for v in raw)
        distinct[key]=tuple(raw)
    return list(distinct)


def frames_of(q):
    x,y,z,w=map(int,q);n=x*x+y*y+z*z+w*w
    A=[[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],
       [2*(x*y+w*z),w*w+y*y-x*x-z*z,2*(y*z-w*x)],
       [2*(x*z-w*y),2*(y*z+w*x),w*w+z*z-x*x-y*y]]
    B=[A[2],[-s for s in A[1]],A[0]]
    if any(sum(A[i][k]*A[j][k] for k in range(3))!=(n*n if i==j else 0) for i in range(3) for j in range(3)):
        raise ArithmeticError('incorrect rational round rotation')
    return np.asarray((A,B),dtype=float)/n,(A,B)


def separated_axes(labels):
    rays=marked_rays(labels);P=np.array(rays,dtype=float)
    if not len(P):return (1,2,3,7)
    P/=np.linalg.norm(P,axis=1)[:,None];choices=[]
    for i in range(1,97):
        q=(1+(7*i)%17,2+(11*i)%19,1+(13*i)%23,19+i%19)
        frames,ints=frames_of(q);score=2.;ok=True
        for R,mat in zip(frames,ints,strict=True):
            heights=P@R[2];order=np.argsort(heights)
            # Compare the exact height sign and squared height without an algebraic square root.
            keys=set()
            for r in rays:
                v=sum(a*b for a,b in zip(mat[2],r,strict=True));n=sum(x*x for x in r)
                key=((v>0)-(v<0),v*v/n)
                if key in keys:ok=False;break
                keys.add(key)
            if not ok:break
            if len(order)>1:score=min(score,float(np.min(np.diff(heights[order]))))
        if ok and score>1.e-11:choices.append((score,q))
    return max(choices)[1] if choices else None


def interpolate(z,heights,values):
    if not len(heights):return np.zeros_like(z),np.zeros_like(z),np.zeros_like(z)
    if len(heights)==1:return np.full_like(z,values[0]),np.zeros_like(z),np.zeros_like(z)
    i=np.clip(np.searchsorted(heights,z,side='right')-1,0,len(heights)-2)
    diff=heights[i+1]-heights[i];d=values[i+1]-values[i];s=np.clip((z-heights[i])/diff,0.,1.)
    return (values[i]+d*s**3*(10-15*s+6*s*s),
            30*d*s*s*(1-s)**2/diff,60*d*s*(1-s)*(1-2*s)/diff**2)


class PinnedAngular(AreaProfile):
    def __init__(self,S,frame,marks):
        mean,_,_,_,mass,U=positive_data(S,exact=True)
        self.mean=np.asarray(mean,dtype=float);self.mass=float(mass)
        self.positive={i:float(a) for i,a in S.items() if a}
        self.Z=np.array([0.,1.]);self.left=self.right=np.array([1.])
        self.U=derivative_table({k:float(v) for k,v in U.items()})
        self.degree=max([0]+[max(key) for key in U]);self.frame=frame
        self.marks=marks@frame.T
        self.order=np.argsort(self.marks[:,2]);self.heights=self.marks[self.order,2]
        if len(self.heights)>1 and np.min(np.diff(self.heights))<=0:raise ValueError('coincident finite interpolation heights')
        self.next_density={(j,0,0):v for j,v in enumerate(mean) if v}

    @lru_cache(maxsize=64)
    def marker_phase(self,amount):
        if not len(self.marks):return np.empty(0)
        return -super().primitive(self.marks,amount,False)[self.order]

    def primitive(self,P,amount,jets):
        c,c1,c2=interpolate(P[:,2],self.heights,self.marker_phase(float(amount)))
        v=super().primitive(P,amount,jets)
        if not jets:return v+c
        u,g,H=v;g[:,2]+=c1;H[:,2,2]+=c2
        return u+c,g,H

    def inverse_value(self,Y,amount):
        z=Y[:,2];h=Y[:,:2]
        # Each of the normalized primitive and the interpolated mark phase
        # lies in [-2*pi,2*pi]. The latter has zero longitude derivative.
        gauge=interpolate(z,self.heights,self.marker_phase(float(amount)))[0]
        lo=gauge-7.;hi=gauge+7.;s=gauge.copy()
        active=np.arange(len(z))
        for _ in range(64):
            if not len(active):break
            j=active;r=rot(h[j],-s[j]);P=np.column_stack((r,z[j]));u=self.primitive(P,amount,False)
            # Exact derivative identity for the same longitude primitive, including its zero-mode gauge.
            x,y,zz=P.T
            density=sum(a*x**i*y**k*zz**l for (i,k,l),a in self.positive.items())
            mean=np.polynomial.polynomial.polyval(zz,self.mean)
            v=s[j]-u;der=((1-amount)*self.mass+amount*density)/((1-amount)*self.mass+amount*mean)
            if np.any(der<=0):raise ArithmeticError('finite polynomial angle derivative lost positivity')
            keep=(np.abs(v)>3.e-14)&(hi[j]-lo[j]>1.e-14)
            lo[j]=np.where(v<0.,s[j],lo[j]);hi[j]=np.where(v<0.,hi[j],s[j])
            candidate=s[j]-v/der
            candidate=np.where((lo[j]<candidate)&(candidate<hi[j]),candidate,(lo[j]+hi[j])/2)
            s[j[keep]]=candidate[keep];active=j[keep]
        if len(active):raise ArithmeticError('the true positive angle inverse did not resolve this observation')
        return np.column_stack((rot(h,-s),z))

    def physical_six(self,M,amount,inverse=False):
        return self.six(M@self.frame.T,amount,inverse)@self.frame


def positive_polynomial(terms,floor):
    positive={(0,0,0):Q(floor)}
    for i,a in terms:
        for j,b in terms:
            key=tuple(v+w for v,w in zip(i,j,strict=True))
            positive[key]=positive.get(key,Q(0))+Q(float(a))*Q(float(b))
    return positive


class AngularTransport:
    def __init__(self,desc):
        frames,_=frames_of(desc['quaternion'])
        rays=marked_rays(desc['locks']);P=np.array(rays,dtype=float).reshape(-1,3)
        P=P/np.linalg.norm(P,axis=1)[:,None] if len(P) else P
        self.maps=[]
        for name in ('reference_terms','trial_terms'):
            S=positive_polynomial(desc[name],desc['positive_floor'])
            maps=[]
            for j in range(desc['averages']):
                m=PinnedAngular(S,frames[j%2],P);maps.append(m);S=m.next_density
            self.maps.append(maps)

    def rechart(self,M,amount):
        if amount==0:return M,np.zeros(len(M),dtype=bool)
        # Below the inner cutoff the ambient extension is identically unchanged.
        ix=np.flatnonzero(np.linalg.norm(M[:,0]/SCALE,axis=1)>.06)
        out=M.copy();used=np.zeros(len(M),dtype=bool)
        if not len(ix):return out,used
        z=M[ix];P=unit_jets(z);raw=radial((P*SCALE).transpose(2,0,1))
        dot0=sum(prod(z[:,:,i],raw[:,:,i]) for i in range(3))
        sq=sum(prod(raw[:,:,i],raw[:,:,i]) for i in range(3))
        gamma=prod(dot0,reciprocal(sq));cut=radial_cut(gamma)
        keep=np.any(cut!=0.,axis=1)
        if not np.any(keep):return out,used
        pp=P[keep];ix=ix[keep];z=z[keep];gamma=gamma[keep];cut=cut[keep]
        for m in self.maps[0]:pp=m.physical_six(pp,amount)
        for m in reversed(self.maps[1]):pp=m.physical_six(pp,amount,True)
        on=radial((pp*SCALE).transpose(2,0,1))
        out[ix]=np.stack([z[:,:,i]+prod(cut,prod(gamma,on[:,:,i])-z[:,:,i]) for i in range(3)],axis=-1)
        used[ix]=True;return out,used


class AreaCharts(CoupledCharts):
    def __init__(self,*args):
        super().__init__(*args);self.area_cache={}

    def rechart(self,M,t):
        used=np.zeros(len(M),dtype=bool);weight=self.weights(t)
        for d in self.changes:
            a=float(weight[d['node']])
            if 'area_id' in d:
                if d['area_id'] not in self.area_cache:self.area_cache[d['area_id']]=AngularTransport(d)
                M,b=self.area_cache[d['area_id']].rechart(M,float(d['gain'])*a)
            elif 'matrix' in d:M,b=matrix_chart(M,d,a)
            else:M,b=map_material(M,d,float(d['fraction'])*a)
            used|=b
        return M,used


def fit_density(P,density,degree,frame):
    p=P@frame.T
    # z^2=1-x^2-y^2 on the sphere. Omitting z-exponents >=2 removes the polynomial restriction's nullspace.
    indices=[(i,j,k) for k in (0,1) for i in range(degree+1) for j in range(degree+1) if i+j+k<=degree]
    X=np.column_stack([p[:,0]**i*p[:,1]**j*p[:,2]**k for i,j,k in indices])
    target=np.sqrt(np.maximum(1.e-14,density/np.mean(density)-1./256))
    b,_,rank,_=np.linalg.lstsq(X,target,rcond=1.e-11)
    fit=1./256+(X@b)**2;rat=density/np.mean(density)/fit
    return [[list(i),float(a)] for i,a in zip(indices,b,strict=True)],dict(rank=int(rank),
                measured_min=float(np.min(rat)),measured_max=float(np.max(rat)))


def make_plan(nets,t,node,locks,q,degree,averages):
    if q is None:return None,dict(reason='no tested pair of rational orthogonal axes separated every distinct locked ray')
    frame=frames_of(q)[0][0];labels=[];targets=[];measured=[]
    for net in nets:
        p=unit_jets(net.raw)
        round_area=np.linalg.norm(np.cross(p[:,1],p[:,2]),axis=1)
        wide=net.wide;actual=net.geometry(t,False)
        rho=lambda Y:np.linalg.norm(np.cross(Y[:,1],Y[:,2]),axis=1)/round_area
        labels.append(p[:,0]);targets.append(rho(wide));measured.append(rho(actual))
    P=np.concatenate(labels);target=np.concatenate(targets);current=np.concatenate(measured)
    # Each repeated material point receives one least-squares vote in the proposed profile.
    # The nonlinear acceptance observes both original material grids, including repeated or seam rows.
    _,indices=np.unique(np.round(P,13),axis=0,return_index=True)
    a,am=fit_density(P[indices],target[indices],degree,frame)
    b,bm=fit_density(P[indices],current[indices],degree,frame)
    desc=dict(node=int(node),quaternion=list(q),locks=[list(v) for v in sorted(locks)],reference_terms=a,trial_terms=b,
              positive_floor='1/256',averages=int(averages),design_time=float(t))
    desc['area_id']=hashlib.sha256(json.dumps(desc,sort_keys=True).encode()).hexdigest()
    check=dict(ref_fit=am,current_fit=bm,points=int(len(indices)),degree=int(degree),stages=int(averages),
        sampled_area_ratio_min=float(np.min(current/target)),sampled_area_ratio_max=float(np.max(current/target)))
    return desc,check
