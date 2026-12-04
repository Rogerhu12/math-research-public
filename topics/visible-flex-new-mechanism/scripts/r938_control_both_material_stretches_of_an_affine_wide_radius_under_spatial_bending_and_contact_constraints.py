"""Use both actual material singular values while changing a closed positive-radius spatial annulus."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import cylindrical,cartesian,product,inverse,roof
import r938_bound_the_full_ambient_hessian_on_cross_height_chords_of_the_registered_wide_annulus as level
P=level.P

class Radius:
    def __init__(self,parent,c,options):
        self.parent=parent;self.control=c;self.world=parent.world
        self.limit=options['origin_ceiling'];self.cap=options['control_limit']
        def bank(knots,clamp):
            knots=np.asarray(knots);t=np.r_[np.repeat(knots[0],5),knots,np.repeat(knots[-1],5)]
            eye=np.eye(len(t)-6)
            return BSpline(t,eye[:,3:-3] if clamp else eye,5,extrapolate=False)
        self.x=bank(options['radius_knots'],True);self.ang=bank(options['angle_knots'],False)
        self.size=self.x.c.shape[1]*self.ang.c.shape[1]
    def prepare(self,x,phi):
        r,z,er,et=cylindrical(self.parent.out(x,phi,self.control),phi)
        cap=roof(z,self.limit);w=product(r,inverse(cap));w=-w;w[0]+=1
        if min(w[0])<=0:raise ValueError('The old radius exceeds the fixed origin-ball ceiling')
        w=product(r,w);b=[self.x(x,nu=j) for j in range(3)]
        t=(1-np.cos(2*phi))/2;tp=np.sin(2*phi)[:,None];tpp=2*np.cos(2*phi)[:,None]
        v=[self.ang(t),self.ang(t,nu=1)*tp,self.ang(t,nu=2)*tp**2+self.ang(t,nu=1)*tpp]
        g=np.stack([np.einsum('ni,nj->ijn',b[i],v[j]).reshape(self.size,-1)
                    for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        return r,np.moveaxis(product(w[:,None,:],g),0,1),z,er,et
    def evaluate(self,data,c,der=False):
        if max(abs(c))>self.cap+1e-10:raise ValueError('The prescribed coefficient box was crossed')
        r,g,z,er,et=data;X=cartesian(r+np.tensordot(c,g,axes=1),er,et);X[:,:,2]=z
        return (X,cartesian(g,er,et)) if der else X
    def out(self,x,u,c):return self.evaluate(self.prepare(x,u),c)

class MetricCone:
    def __init__(self,site,c,prof,state):
        a,p=prof.read(site.ts,state);scale=np.stack((np.sqrt(a),1/p))
        D=site.field(c)[1:3]*scale[:,:,None,None]
        J=site.basis[:,1:3]*scale[None,:,:,None,None]
        self.D=np.moveaxis(D,0,-1).reshape(-1,3,2);self.J=np.moveaxis(J,1,-1).reshape(len(c),-1,3,2)
        U,s,V=np.linalg.svd(self.D,full_matrices=False)
        self.frame=U@V;self.floor=np.minimum(1.,s[:,1]);self.current=s
        self.H=np.einsum('sia,nsib->nsab',self.frame,self.J)
        self.H=(self.H+self.H.swapaxes(-1,-2))/2
    def cuts(self,ds,limit):
        d=self.D+np.tensordot(ds,self.J,axes=1)
        U,s,V=np.linalg.svd(d,full_matrices=False)
        H=np.einsum('sia,sib->sab',self.frame,d);H=(H+H.swapaxes(-1,-2))/2
        l,Y=np.linalg.eigh(H);l=l[:,0];v=Y[:,:,0]
        low=1+self.floor**2-2*self.floor*l
        high=s[:,0]**2-1
        unpack=[]
        for values,kind in ((high,0),(low,1)):
            ix=np.argsort(-values)[:limit]
            if not len(ix):continue
            if kind==0:
                world=U[ix,:,0]*s[ix,0,None];ray=V[ix,0,:]
                j=2*np.einsum('si,nsia,sa->sn',world,self.J[:,ix],ray)
            else:
                j=-2*self.floor[ix,None]*np.einsum('sa,nsab,sb->sn',v[ix],self.H[:,ix],v[ix])
            unpack.append((values[ix]-j@ds,j))
        # Keep the lower singular-value implication on its positive branch.
        ids=np.argsort(l)[:max(8,limit//3)]
        J=np.einsum('sa,nsab,sb->sn',v[ids],self.H[:,ids],v[ids])
        return unpack,(-l[ids]+J@ds,-J),dict(upper_gram_excess=float(high.max()),
                  lower_gram_bound=float(low.max()),minimum_symmetric_stretch=float(l.min()),
                  actual_lower_gram_excess=float(np.max(1-s[:,1]**2)),actual_upper_stretch=float(s[:,0].max()))
    @staticmethod
    def fixed_height_floor(site,c,prof,state):
        a,p=prof.read(site.ts,state);scale=np.stack((np.sqrt(a),1/p))
        F=site.field(c);d=F[1:3]*scale[:,:,None,None]
        z=np.moveaxis(d[:,:,:,2],0,-1);xy=F[0,:,:,:2];r=np.linalg.norm(xy,axis=-1)
        phi=np.moveaxis((xy[None,:,:,0]*d[:,:,:,1]-xy[None,:,:,1]*d[:,:,:,0])/r**2,0,-1)
        # z and phi are fixed under every radius edit. At each material point |dR|^2 is positive semidefinite.
        oldr=np.stack([part[0][0] for part in site.parts]);Z=F[0,:,:,2]
        C=np.sqrt(site.fit.limit**2-Z*Z);room=oldr*(1-oldr/C)
        low=oldr-site.fit.cap*room;high=oldr+site.fit.cap*room
        def largest(radius):
            return np.linalg.eigvalsh(z[:,:,:,None]*z[:,:,None,:]+radius[:,:,None,None]**2*phi[:,:,:,None]*phi[:,:,None,:])[:,:,-1]
        bottom=largest(low)-1;top=1-largest(high)
        i,j=np.unravel_index(np.maximum(bottom,top).argmax(),r.shape)
        # Even a freely chosen dR cannot put BOTH eigenvalues above lambda_max of the two fixed terms.
        return dict(any_radius_squared_speed=float(np.max(np.sum(z*z,axis=-1))),
                    shape_box_necessary_error=float(max(0,bottom[i,j],top[i,j])),
                    lower_side=float(top.max()),upper_side=float(bottom.max()),at=[float(site.ts[i]),float(site.angles[j])])

def solve(c,site,mark,hard,k0,prof,state,stage):
    _,data=P.old.stats(site,c,hard,k0,True);f,g,rows,balls,rad=data
    n=len(c);nc=n+3;A=[];b=[]
    def add(v,j,family):
        a=np.zeros((len(v),nc));a[:,:n]=j
        if family is not None:a[:,n+family]=-1
        A.append(a);b.append(-np.asarray(v))
    v,j=zip(*rows);add(v,np.stack(j),0)
    if balls:
        v,j=zip(*balls);add(1+6*np.asarray(v),6*np.stack(j),1)
    tr=P.diam.trust_rows(f,g,stage['trust'],stage['trust_rows'])
    tr=np.pad(tr,((0,0),(0,3)));A.extend((tr,-tr));b.extend((np.ones(len(tr)),np.ones(len(tr))))
    C=MetricCone(mark,c,prof,state);ds=np.zeros(n);it=[];limit=stage['limit'];cap=site.fit.cap
    lo=np.maximum(-limit,-cap-c);hi=np.minimum(limit,cap-c)
    for i in range(stage['exchanges']):
        planes,positive,before=C.cuts(ds,100 if i==0 else 28)
        for v,j in planes:add(v,j,2)
        add(positive[0],positive[1],None)
        sol=linprog(np.r_[np.zeros(n),stage['weights']],A_ub=np.vstack(A),b_ub=np.concatenate(b),
                    bounds=list(zip(lo,hi))+[(0,None),(1,None),(0,None)],method='highs')
        if not sol.success:raise ValueError(sol.message)
        ds=sol.x[:n];_,_,check=C.cuts(ds,0)
        excess=max(check['upper_gram_excess']-sol.x[-1],check['lower_gram_bound']-sol.x[-1],-check['minimum_symmetric_stretch'])
        it.append(dict(rows=sum(map(len,b)),maximum_violation=float(excess),epigraph=sol.x[n:].tolist()))
        if excess<=2e-5:break
    jets,frac=P.diam.fit.trust(f,np.tensordot(ds,g,axes=1),stage['trust'])
    _,_,out=C.cuts(frac*ds,0)
    return ds*frac,dict(exchanges=it,raw_check=check,accepted_direction_check=out,trust_scale=float(frac),jets=jets)
