"""Change the spherical area registration and the radial physical movie with a common material strain objective."""
from pathlib import Path
from fractions import Fraction
import sys,json
import numpy as np
from numpy.polynomial import Legendre
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import r940_jointly_release_the_initial_diameter_and_both_ends_of_the_high_degree_fold_corrected_spherical_movie as parent

prior,old,loop=parent.prior,parent.old,parent.loop
tr=loop.base.transpose
def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def clock(t):return np.array([t,4*t*(1-t)])
def axes():
    return unit(np.array([[1.,0,0],[0,1,0],[0,0,1],[1,1,1],[1,2,-1],[-1,1,2]]))
def partial(p,D,axis,level,coeff):
    z=p@axis;v=p-z[:,None]*axis
    pol=Legendre.basis(level);a=pol(z);ap=pol.deriv()(z);f,b=coeff[:,None]*a
    fp,bp=coeff[:,None]*ap
    znew=z+(1-z*z)*f;zp=1-2*z*f+(1-z*z)*fp
    rad=1-2*z*f-(1-z*z)*f*f
    assert min(rad)>.05 and min(zp)>.1
    scale=np.sqrt(rad);sp=(-f-z*fp+z*f*f-(1-z*z)*f*fp)/scale
    cos=np.cos(b)[:,None];sin=np.sin(b)[:,None];rv=cos*v+sin*np.cross(axis,v)
    dz=np.einsum('a,nak->nk',axis,D)
    dv=D-axis[None,:,None]*dz[:,None,:]
    dr=cos[:,:,None]*dv+sin[:,:,None]*np.cross(axis,dv,axisb=1,axisc=1)
    extra=sp[:,None]*rv+scale[:,None]*bp[:,None]*np.cross(axis,rv)+zp[:,None]*axis
    return scale[:,None]*rv+znew[:,None]*axis,scale[:,None,None]*dr+extra[:,:,None]*dz[:,None,:]
def mapping(p,t,coefs,levels):
    D=loop.core.frames(p)
    for axis,l,c in zip(axes(),levels,coefs):
        val=clock(t)@c
        if np.any(val):p,D=partial(p,D,axis,l,val)
    return p,tr(loop.core.frames(p))@D
def floor_map(c,levels):
    # Both clock functions have absolute value <=1. Every resulting latitude map fixes both poles.
    ll=np.asarray(levels);margin=1-(2+ll*(ll+1)/2)*np.sum(abs(c[:,:,0]),axis=1)
    return min(margin),np.prod(margin)
class Model:
    def __init__(self,root,state,order,D=None):
        self.W=parent.World(root,state,order);self.x0=state['new_polynomial_directions']
        if D is None:
            delta=parent.clock(.5)@self.x0
            rau=self.W.raw(.5)+self.W.V@delta;sec=self.W.moment(.5,delta)[0]
            cf=dict(fold_widths=[.05,.2,.45],smoothings=[.014,.055],rank_cut=.007)
            g=prior.fold_guide(rau,self.W.V,self.W.w,sec,self.W.modes.degrees,cf)
            self.D=np.column_stack((g[:,:4],np.eye(self.W.N)[:,:3]))
        else:self.D=D
    def split(self,x):return x[:2*self.D.shape[1]].reshape(2,-1),x[2*self.D.shape[1]:].reshape(6,2,2)
    def physical(self,q,t):
        d=parent.clock(t)@self.x0+ self.D@(clock(t)@q);return d,*self.W.moment(t,d)
    def world(self,t,points,d,sec,c,levels):
        p,J=mapping(points,t,c,levels);v,j,r,m=self.W.coords(t,p);v0=(v,j@J,r,m)
        return prior.geometry(v0,d,sec)
class Window:
    def __init__(self,M,points,times,marks,weights,R,levels):
        self.M=M;self.p=points;self.times=times;self.marks=marks;self.weights=weights;self.R=R;self.levels=levels
        z=np.zeros(2*M.D.shape[1]+24);q,c=M.split(z);d,s,_=M.physical(q,0.)
        g=M.world(0.,points,d,s,c,levels)[1];self.wh=np.linalg.inv(np.linalg.cholesky(g))
        self.initial_marks=M.world(0.,marks,d,s,c,levels)[0]
    def value(self,x):
        q,c=self.M.split(x);floor,jdet=floor_map(c,self.levels)
        if floor<.2:raise ArithmeticError("increasing latitude margin")
        mas=[];gram=[];focal=[];support=[];sign=None
        for t in self.times:
            d,s,m=self.M.physical(q,t);_,g,k,h=self.M.world(t,self.p,d,s,c,self.levels)
            mas.append(m);gram.append(old.specs(g,self.wh));focal.append(self.R*k);support.append(h-self.R)
            if t==1:
                xm=self.M.world(t,self.marks,d,s,c,self.levels)[0]
                sign=old.signed_values(self.initial_marks,xm,self.weights)
        return (np.array(mas)-mas[0],np.array(gram),np.array(focal),np.array(support),
                sign-3*self.R,float(floor),float(jdet))
def summary(v):
    return [float(max(abs(v[0]))),float(np.max(abs(v[1]))),float(np.max(abs(v[2]))),
            float(np.min(v[3])),float(min(v[4])),*v[4].tolist(),v[5],v[6]]
def addresses(v,cfg):
    return [np.unravel_index(np.argsort(-abs(a).ravel())[:count],a.shape) for a,count in zip(v[1:3],(cfg['metric_rows'],cfg['focal_rows']))]+[np.unravel_index(np.argsort(v[3].ravel())[:8],v[3].shape)]
def packed(v,ids):return np.r_[v[0][1:],v[1][ids[0]],v[2][ids[1]],v[3][ids[2]],v[4]]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda f:np.load(next(root.rglob(f)))
    state=get('actual-fold-sphere-with-both-endpoints-and-own-initial-diameter-released.npz');base=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    M=Model(root,state,cfg['order']);x=np.zeros(2*M.D.shape[1]+24);levels=cfg['levels']
    w=base['weights'];use=w.max(axis=0)>0;w=w[:,use];marks=base['marked'][use]
    p=loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([-.038,.136,.082]).as_matrix()
    times=np.linspace(0,1,cfg['times']);R=cfg['initial_diameter_bound']/10
    flow=Window(M,p,times,marks,w,R,levels);v=flow.value(x);init=summary(v);records=[];accepted=[]
    for step in range(cfg['steps']):
        ids=addresses(v,cfg);sel=np.unique(np.concatenate([z[1] for z in ids]))
        local=Window(M,p[sel],times,marks,w,R,levels)
        add=[(a[0],np.searchsorted(sel,a[1]),*a[2:]) for a in ids]
        pack=lambda y:packed(local.value(y),add)
        b=pack(x);assert np.max(abs(b-packed(v,ids)))<5e-10
        fd=cfg['fd'];J=np.array([(pack(x+e)-pack(x-e))/(2*fd) for e in np.eye(len(x))*fd]).T
        n0=len(times)-1;n1=n0+len(ids[0][0]);n2=n1+len(ids[1][0]);A=[];B=[];start=summary(v)
        for j,(row,z) in enumerate(zip(J,b)):
            if j<n2:
                slack=[-float(j<n0),-float(n0<=j<n1)]
                limit=cfg['focal_guard'] if j>=n1 else 0.
                A.extend((np.r_[row,slack],np.r_[-row,slack]));B.extend((limit-z,limit+z))
            else:A.append(np.r_[-row,0.,0.]);B.append(z-(cfg['sign_guard'] if j>=len(b)-2 else .02))
        trust=np.r_[np.full(len(x)-24,cfg['physical_trust']),np.full(24,cfg['material_trust'])]
        lp=linprog(np.r_[np.zeros(len(x)),cfg['mass_weight']/start[0],(1-cfg['mass_weight'])/start[1]],
            A_ub=A,b_ub=B,bounds=[(-a,a) for a in trust]+[(0,None)]*2,method='highs')
        if not lp.success:print('LOCAL ACTIVE CONTACT LP',lp.message,flush=True);break
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            nx=x+a*lp.x[:-2]
            try:nv=flow.value(nx)
            except (ValueError,ArithmeticError,AssertionError):continue
            q=summary(nv);records.append([step,a,*q])
            if q[0]>=start[0]-1e-7 or q[1]>=start[1]-1e-7 or q[2]>=1 or min(q[3],q[4])<=0:continue
            v,x=nv,nx;accepted.append([step,a,*q]);print('TRUE CHANGE OF PHYSICAL SHAPE AND MATERIAL LATITUDE',accepted[-1],flush=True);break
        else:break
    q,c=M.split(x);np.savez_compressed(out/'actual-sphere-after-changing-its-physical-folds-and-positive-latitude-densities.npz',
        **{k:state[k] for k in state.files},fold_guide=M.D,fold_time_coefficients=q,axes=axes(),levels=levels,latitude_and_twist=c)
    Ma=Model(root,state,cfg['audit_order'],M.D);pa=loop.joint.sphere(cfg['audit_level'])[0]@Rotation.from_rotvec([.117,.044,-.08]).as_matrix()
    audit=Window(Ma,pa,np.linspace(0,1,cfg['audit_times']),marks,w,R,levels)
    exact=[1-(2+Fraction(l*(l+1),2))*sum(abs(Fraction.from_float(float(a))) for a in row[:,0]) for l,row in zip(levels,c)]
    exact_product=Fraction(1)
    for vj in exact:
        assert vj>0
        exact_product*=vj
    report=dict(start=init,accepted=accepted,trials=records,work=summary(v),audit=[summary(audit.value(y)) for y in (0*x,x)],
                all_time_layer_derivative_lower=[str(vj) for vj in exact],whole_composition_area_jacobian_lower=str(exact_product))
    print('INDEPENDENT WHOLE SPHERE DENSITY FOLD AND STRAIN',report['audit'],flush=True)
    (out/'whole-sphere-physical-and-positive-density-steps.json').write_text(json.dumps(report))
if __name__=='__main__':main()
