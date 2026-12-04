"""Choose the two positive radial metric coefficients and deform the wide Cartesian surface on a frozen material chart."""
import numpy as np
from scipy.optimize import minimize_scalar,linprog
from scipy.interpolate import make_interp_spline
from r938_register_the_wide_world_by_the_two_opposed_normal_fans_and_a_positive_physical_arclength_clock import pull
import r938_preserve_the_two_registered_mirror_lengths_while_releasing_the_other_nonconvex_wide_sections as mirror
from r938_differentiate_the_entire_registered_wide_normal_geodesic_and_its_jacobi_field_under_a_physical_shape_change import angular
from r938_exchange_the_true_focal_width_against_curvature_and_two_moving_ball_contacts_of_the_wide_surface import trust_rows,fit

def paired(world,x,u):
    """Directly evaluate the original two bound rim functions at each requested angle."""
    d=world.data(u);B=[world.base(x,i) for i in range(3)]
    def r(i,j):
        return (2 if j==2 else 1)*(np.einsum('ni,in->n',B[i],d['co'][:,j])+world.B(x,i)*d['amp'][j])
    e=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=1);v=np.stack((-e[:,1],e[:,0],e[:,2]),axis=1)
    def comb(a,b):return a[:,None]*e+b[:,None]*v
    a,ax,ap=r(0,0),r(1,0),r(0,1)
    f=np.stack((comb(a,0*a),comb(ax,0*a),comb(ap,a),comb(r(2,0),0*a),comb(r(1,1),ax),comb(r(0,2)-a,2*ap)))
    for i,j in ((0,0),(2,1),(5,2)):f[i,:,2]=(2 if j==2 else 1)*(d['Z'][j]+x*d['D'][j])
    f[1,:,2]=d['D'][0];f[4,:,2]=d['D'][1]
    return f

def position_columns(world,x,p):
    ref=world.parent;space=world.family;fam=space.reference;nv=fam.size;data=ref.seed.data(p)
    def radial(i,j):
        card=mirror.card(p,j);a=ref.df.T@card
        a[-1]-=data['amp'][j]-fam.axes_data['amp'][0]@card
        a*=world.B(x,i)
        a[:-2]+=np.einsum('qi,kq->ikq',fam.bs(x,i),mirror.harmonics(p,fam.degree,j)).reshape(nv-2,len(x))
        tail=np.einsum('qi,kq->ikq',space.basis(x,i),angular(p,space.extra_degree,j)).reshape(-1,len(x))
        return np.r_[a,tail]
    e=np.stack((np.cos(p),np.sin(p),np.zeros_like(p)),axis=1);u=np.stack((-e[:,1],e[:,0],e[:,2]),axis=1)
    a=radial(0,0)[:,:,None];return radial(1,0)[:,:,None]*e,radial(0,1)[:,:,None]*e+a*u

def one_metric(f):
    I=np.einsum('ani,bni->nab',f[1:3],f[1:3]);E=I[:,0,0];G=I[:,1,1]
    if np.min(E*G-I[:,0,1]**2)<=0:raise ValueError('Nonimmersed material row')
    def ratio(logt,all_data=False):
        scale=np.array([np.exp(-.5*logt),1.]);v=np.linalg.eigvalsh(I*(scale[:,None]*scale))
        low,high=v[:,0].min(),v[:,1].max()
        return (low,high) if all_data else np.log(high)-np.log(low)
    start=np.log(np.mean(E)/np.mean(G));cond=np.exp(ratio(start))
    a=np.log(E.max()/(cond*G.min()));b=np.log(cond*E.min()/G.max())
    t=minimize_scalar(ratio,bounds=(a,b),method='bounded',options={'xatol':5e-11}).x if b>a+1e-11 else start
    l,h=ratio(t,True);Q=(l+h)/2;return np.exp(t)*Q,Q,(h-l)/(h+l)

class Stations:
    def __init__(self,chart,t,u):
        self.t=t;self.u=u;self.rows=[]
        for a in t:
            x,p,info=chart.map(np.full_like(u,a),u)
            self.rows.append((x,p,info))
    def fields(self,world,table=None):
        out=[]
        for x,p,_ in self.rows:
            f=table.field(x[0],p[0]) if table is not None else paired(world,x[0],p[0])
            out.append(pull(f,x,p))
        return np.stack(out)
    def reference(self,world,table=None):
        return np.array([one_metric(f) for f in self.fields(world,table)])
    def evaluate(self,world,clock,differential=False,table=None):
        target=np.exp(make_interp_spline(clock[:,0],np.log(clock[:,1:3]),k=3,bc_type='natural')(self.t))
        f=self.fields(world,table);values=[];columns=[];I=[]
        for z,(x,p,info),m in zip(f,self.rows,target):
            W=z[1:3]/np.sqrt(m)[:,None,None]
            gram=np.einsum('ani,bni->nab',W,W);v,R=np.linalg.eigh(gram);values.append(v-1);I.append(gram)
            if differential:
                dx,dp=position_columns(world,x[0],p[0])
                dT=(dx*x[1,:,None]+dp*p[1,:,None])/np.sqrt(m[0])
                dU=(dx*x[2,:,None]+dp*p[2,:,None])/np.sqrt(m[1])
                e=R[:,0,:,None]*W[0,:,None,:]+R[:,1,:,None]*W[1,:,None,:]
                var=R[None,:,0,:,None]*dT[:,:,None,:]+R[None,:,1,:,None]*dU[:,:,None,:]
                columns.append(2*np.einsum('nij,knij->nik',e,var))
        v=np.stack(values);I=np.stack(I);a=np.unravel_index(abs(v).argmax(),v.shape)
        report=dict(maximum=float(np.max(abs(v))),rms=float(np.sqrt(np.mean(v*v))),minimum_eigenvalue=float(1+v.min()),
                    maximum_eigenvalue=float(1+v.max()),peak_location=[float(self.t[a[0]]),float(self.u[a[1]])],
                    maximum_normalized_shear=float(np.max(abs(I[:,:,0,1]))),min_chart_jacobian=min(q[2]['minimum_chart_jacobian'] for q in self.rows))
        return report,v,np.stack(columns) if differential else None,f

def weighted_shape(world,linear,values,J,weight,o):
    f,cols,groups=linear;n=len(world.v);mat=[];rhs=[]
    def add(val,gr,j):
        R=np.zeros((len(val),n+5));R[:,:n]=gr;R[:,n+j]=-1;mat.append(R);rhs.append(-np.asarray(val))
    v=values.ravel();g=J.reshape(len(v),n)
    add(v,g,0);add(-v,-g,0)
    for j,rows in enumerate(groups,1):
        if rows:
            z,G=zip(*rows);add(z,np.stack(G),j)
    T=trust_rows(f,cols,o['pullback_trust'],o['trust_sites'])
    T=np.pad(T,((0,0),(0,5)));mat.extend((T,-T));rhs.extend((np.ones(len(T)),np.ones(len(T))))
    b=np.full(n,o['pullback_control_limit']);nb=world.family.reference.size;b[nb-2]*=2;b[nb-1]*=7
    lo=-b;hi=b.copy();lo[nb-2]=max(lo[nb-2],-.045-world.v[nb-2]);hi[nb-2]=min(hi[nb-2],.14-world.v[nb-2]);lo[nb-1]=max(lo[nb-1],-world.v[nb-1]);hi[nb-1]=min(hi[nb-1],1-world.v[nb-1])
    q=linprog(np.r_[np.zeros(n),weight],A_ub=np.vstack(mat),b_ub=np.concatenate(rhs),bounds=list(zip(lo,hi))+[(0,None)]*2+[(1,None)]*3,method='highs')
    if not q.success:raise ValueError(q.message)
    step=q.x[:n];jet,scale=fit.trust(f,np.tensordot(step,cols,axes=1),o['pullback_trust'])
    return step*scale,dict(objective=float(q.fun),epigraph=q.x[n:].tolist(),relative_eigen_rows=2*len(v),trust_rows=2*len(T),jet=jet,scale=scale)
