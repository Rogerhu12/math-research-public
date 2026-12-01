"""Combine actual returned projective-shell trajectories with two independently moving endpoints."""
from types import SimpleNamespace
import numpy as np
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import product
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical

CROSS=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))


def sphere_modes(n):
    u=np.eye(3)[np.argmin(abs(n),axis=1)]
    u-=np.sum(u*n,axis=1)[:,None]*n
    u/=np.linalg.norm(u,axis=1)[:,None]
    xyz=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1)
    one=np.zeros_like(xyz[:,:,0]);one[:,0]=1.
    first=np.concatenate((one[:,:,None],xyz),axis=2)
    rest=np.stack([product(xyz[:,:,i],xyz[:,:,j]) for i,j in CROSS],axis=2)
    return np.concatenate((first,rest),axis=2)


def clock(theta):
    if theta==0.:return np.array((0.,0.))
    if theta==np.pi:return np.array((1.,0.))
    t=theta/np.pi
    return np.array((t*t*(3.-2*t),np.sin(theta)))


class Shell:
    def __init__(self,ch,home,alternatives,side):
        self.chart=ch;self.home=home;self.others=alternatives;self.side=side
        self.m=sphere_modes(ch.labels);self.saved={}
        self.local=4*len(alternatives)+3*self.m.shape[-1];self.size=4*self.local
        self.free=np.einsum('nbk,ij->nbikj',self.m,np.eye(3)).reshape(len(ch.X),6,3,-1)
    def paths(self,theta):
        if theta not in self.saved:
            y=self.home.six(theta)
            self.saved[theta]=(y,[phase.six(theta)-y for phase in self.others])
        return self.saved[theta]
    def arrays(self,theta):
        y,diffs=self.paths(theta);clockwise=clock(theta)
        cols=[]
        for delta in diffs:
            cols.extend(product(self.m[:,:,j],delta)[:,:,:,None] for j in range(4))
        base=np.concatenate([*cols,self.free],axis=3)
        return y,base,clockwise
    def state(self,theta,co,derivative):
        q=clock(theta)@co.reshape(2,2,self.local)[self.side]
        if derivative:
            y,base,h=self.arrays(theta)
            y=y+base@q
        else:
            y,diffs=self.paths(theta)
            off=4*len(diffs)
            y=y+self.m@q[off:].reshape(-1,3)
            for j,delta in enumerate(diffs):
                y+=product(self.m[:,:,:4]@q[4*j:4*j+4],delta)
        b=SimpleNamespace(X=y,L=self.chart.L,labels=self.chart.labels,weights=self.chart.weights,
                          six=lambda unused:y)
        if derivative:
            # Only local scalar variations are needed by physical(), hence no dense
            # zero columns for the other clock/leg are allocated at each material point.
            P=base.transpose(0,1,3,2).reshape(len(y),6,3*self.local)
            b.P=P;b.V=np.zeros_like(y);b.dim=1+3*P.shape[2]
            diag=np.array([1+9*j+4*k for j in range(self.local) for k in range(3)])
            def expand(jac):
                A=jac[...,diag].reshape(jac.shape[:-1]+(self.local,3)).sum(axis=-1)
                full=np.zeros(jac.shape[:-1]+(2,2,self.local))
                full[...,self.side,:,:]=A[...,None,:]*h[:,None]
                return full.reshape(jac.shape[:-1]+(self.size,))
            b.expand=expand
        return b


def measure(pair,turn,phases,co,cfg,linear=False,whole_D=None):
    from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
    from scipy.spatial.distance import pdist
    from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
    a,b=[s.state(np.pi,co,linear) for s in pair]
    a0,b0=a.X[:,0],b.X[:,0];dx=pdist(a0);dy=pdist(b0);ids=edges(np.argmax(dx),len(a0))
    D=float(dx.max());tau=.1*D if whole_D is None else np.nextafter(float(whole_D/10),np.inf)
    i,j=edges(np.argmax(abs(dy-dx)),len(a0));chord=.5*abs(np.linalg.norm(a0[i]-a0[j])-np.linalg.norm(b0[i]-b0[j]))
    reg=registration(a0,b0,rounds=cfg['rounds'])
    material=max(chord,reg['lower'])
    end=edges(np.argmax(dy),len(b0));final_chord=float(dy.max())
    A=[];rhs=[]
    def pointjac(body,ids,force):
        from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import rows
        d=np.zeros((len(ids),6,3));d[:,0]=force
        return body.expand(rows(body,ids,d).sum(axis=0))
    if linear:
        length=lambda X,i,j:np.linalg.norm(X[i]-X[j])
        def dlength(body,X,ij):
            i,j=ij;v=X[i]-X[j];n=length(X,i,j)
            if n<=1.e-10:return np.zeros(co.size)
            return pointjac(body,[i,j],[v/n,-v/n])
        dD=dlength(a,a0,ids)
        def fraction(value,dval,goal,weight):
            if value<goal*D:
                A.append((weight*(dval/D-value*dD/D**2))[None,:])
                rhs.append(np.array([weight*(goal-value/D)]))
        dif=length(b0,i,j)-length(a0,i,j)
        fraction(chord,.5*np.sign(dif)*(dlength(b,b0,(i,j))-dlength(a,a0,(i,j))),.305,2.)
        for v in reg['components']:
            mass=np.asarray(v['weights']);ix=np.asarray(v['indices'],int)
            mass=mass/mass.sum();x=a0[ix];y=b0[ix]
            xc=x-mass@x;yc=y-mass@y;Q=np.asarray(v['rotation'])
            # Registration stores the map x -> x@Q.T. The centering derivative cancels under the fixed mass.
            diff=yc-xc@Q.T;vmin=np.sqrt(max(0.,v['lower_squared']))
            if vmin>1.e-10:
                slope=pointjac(b,ix,mass[:,None]*diff/vmin)+pointjac(a,ix,-mass[:,None]*(diff@Q)/vmin)
                fraction(vmin,slope,.306,2.2)
        target=.5*(final_chord-D)
        fraction(target,.5*(dlength(b,b0,end)-dD),.015,1.4)
    scores=[]
    for side,s in enumerate(pair):
        for t in phases:
            cur=s.state(t,co,linear)
            if linear:
                r,res,J,dr=physical(cur,None,tau,cfg,True)
                grad=cur.expand(J)
                if whole_D is None:grad+=.1*dr[:,None]*dD
                A.append(grad);rhs.append(-res)
            else:r=physical(cur,None,tau,cfg)
            scores.append(dict(r,leg=side,angle=float(t)))
    result=dict(D=D,initial_diameter_labels=a.labels[ids],terminal_diameter_labels=b.labels[end],
                finite_material_lower=material,finite_chord_image_difference=.5*(final_chord-D),
                curvature=max(r['curvature_ratio'] for r in scores),ball=min(r['ball_gap'] for r in scores),
                eta=max(r['eta'] for r in scores),distinct=min(r['closest_distinct_sample'] for r in scores),
                phases=scores)
    if not linear:return result
    W=np.concatenate(A);v=np.concatenate(rhs)
    return result,W.T@W,W.T@v
