"""Vary the bounded physical wide annulus and its two material coordinates at a fixed chosen metric."""
import numpy as np
from scipy.optimize import linprog
import r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims as radial
import r938_optimize_the_curvature_and_two_rolling_ball_contacts_of_a_bounded_wide_surface_on_the_registered_metric as previous
from r938_register_the_wide_world_by_the_two_opposed_normal_fans_and_a_positive_physical_arclength_clock import pull
from r938_transport_both_wide_material_coordinates_and_the_world_tangents_on_the_frozen_two_fan_metric import scalar_pull

class Surface(radial.Shape):
    def base(self,f,x,phi):
        src,_,z,er,et=super().base(f,x,phi)
        return src,radial.roof(z,self.cap)-src,z,er,et

    def apply(self,data,parameters,columns=False):
        (src,room,z,er,et),basis=data
        pin,pout=np.split(parameters,2)
        if np.min(parameters)<-1e-12 or np.max(parameters)>.9+1e-12:
            raise ValueError('The nonnegative radius controls are outside the convex box')
        down=np.tensordot(pin,basis,axes=1)
        up=np.tensordot(pout,basis,axes=1)
        r=src-radial.product(src,down)+radial.product(room,up)
        f=radial.cartesian(r,er,et)
        f[:,:,2]=z
        if not columns:return f
        b=np.moveaxis(basis,1,0)
        dr=np.concatenate((-radial.product(src[:,None,:],b),radial.product(room[:,None,:],b)),axis=1)
        return f,radial.cartesian(np.moveaxis(dr,0,1),er,et)

class Material:
    def __init__(self,space,chart,labels,t,u,table):
        self.space=space;self.chart=chart;self.labels=labels
        self.t=np.asarray(t);self.u=np.asarray(u);self.table=table
        self.left=chart.world.P.t;self.length=chart.world.Q.t-self.left

    def fields(self,shape,labels,jacobian=False):
        fields=[];maps=[];derivatives=[];inverse_residual=0
        for station in self.t:
            a,b,bc=self.labels.map(labels,np.full_like(self.u,station),self.u,self.length,self.left)
            x,phi,report=self.chart.map(a[0],b[0])
            xx=scalar_pull(x,a,b);uu=scalar_pull(phi,a,b)
            data=self.space.prepare(xx[0],uu[0],self.table)
            pair=self.space.apply(data,shape,jacobian)
            f,df=pair if jacobian else (pair,None)
            source=pull(f,x,phi)
            fields.append(pull(source,a,b))
            maps.append(np.stack((xx,uu)))
            inverse_residual=max(inverse_residual,report['maximum_clock_inverse_residual'])
            if jacobian:
                directions=[]
                for j in (1,2):
                    sa=source[3]*a[j,:,None]+source[4]*b[j,:,None]
                    sb=source[4]*a[j,:,None]+source[5]*b[j,:,None]
                    ds=df[:,1]*xx[j,:,None]+df[:,2]*uu[j,:,None]
                    dl=bc[0][0][:,:,None]*sa+bc[j][0][:,:,None]*source[1]
                    dv=bc[0][1][:,:,None]*sb+bc[j][1][:,:,None]*source[2]
                    directions.append(np.concatenate((ds,dl,dv)))
                derivatives.append(np.stack(directions))
        fields=np.swapaxes(np.array(fields),0,1);maps=np.stack(maps)
        jac=maps[:,0,1]*maps[:,1,2]-maps[:,0,2]*maps[:,1,1]
        if np.min(jac)<=0:raise ValueError('The composite material chart has a nonpositive sampled Jacobian')
        return fields,derivatives,maps,float(jac.min()),float(inverse_residual)

    def read(self,parameters,labels,clock,state,diff=False):
        F,d,maps,jmin,inv=self.fields(parameters,labels,diff)
        a,p=clock.read(self.t,state)
        m=np.stack((1/a,p*p))
        D=F[1:3]/np.sqrt(m)[:,:,None,None]
        G=np.einsum('atni,btni->tnab',D,D)
        w,V=np.linalg.eigh(G);v=w-1
        maximum=float(abs(v).max());i,j,k=np.unravel_index(abs(v).argmax(),v.shape)
        info=dict(maximum=maximum,rms=float(np.sqrt(np.mean(v*v))),shear=float(abs(G[:,:,0,1]).max()),
                  chart_jacobian=jmin,inverse_residual=inv,peak=[float(self.t[i]),float(self.u[j])],
                  eigenvalue_range=[float(w.min()),float(w.max())])
        if not diff:return info,v,None,F,maps
        J=[]
        for i,row in enumerate(d):
            b=row/np.sqrt(m[:,i])[:,None,None,None]
            ray=np.einsum('naj,ani->nji',V[i],D[:,i])
            vary=np.einsum('naj,akni->knji',V[i],b)
            J.append(2*np.einsum('nji,knji->njk',ray,vary))
        return info,v,np.stack(J),F,maps

def propose(shape,coefficients,labels,spatial,v,J,paths,dp,weights,physical_step,material_step,opt):
    f,columns,curv,balls=spatial
    ns=len(shape);nl=len(coefficients);n=ns+nl;A=[];limits=[]
    def loss(values,derivative,group):
        values=np.asarray(values);T=np.zeros((len(values),n+4))
        T[:,:derivative.shape[1]]=derivative;T[:,n+group]=-1
        A.append(T);limits.append(-values)
    for group,rows in enumerate((curv,balls)):
        if rows:
            y,g=zip(*rows);loss(y,np.stack(g),group)
    value=v.ravel();grad=J.reshape(len(value),n)
    loss(value,grad,2);loss(-value,-grad,2)
    scale=opt['bounded_distance_weight']
    loss([scale*paths['spread']],scale*dp[None,:],3)
    trust=previous.trust_rows(f,columns,opt['bounded_trust'],opt['trust_sites'])
    trust=np.pad(trust,((0,0),(0,nl+4)))
    A.extend((trust,-trust));limits.extend((np.ones(len(trust)),np.ones(len(trust))))
    bounds=list(zip(np.maximum(-shape,-physical_step),np.minimum(.9-shape,physical_step)))
    bounds += [(-material_step,material_step)]*nl+[(0,None),(1,None),(0,None),(0,None)]
    lp=linprog(np.r_[np.zeros(n),weights],A_ub=np.vstack(A),b_ub=np.concatenate(limits),bounds=bounds,method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    ds,dl=lp.x[:ns],lp.x[ns:n]
    measured,step=previous.fit.trust(f,np.tensordot(ds,columns,axes=1),opt['bounded_trust'])
    if labels.bound(coefficients+step*dl)[0]>opt['label_operator_bound']:
        a,b=0.,step
        for _ in range(42):
            mid=(a+b)/2
            if labels.bound(coefficients+mid*dl)[0]<=opt['label_operator_bound']:a=mid
            else:b=mid
        step=a
    return ds*step,dl*step,dict(rows=[len(curv),len(balls),2*len(value),1,2*len(trust)],
                epigraph=lp.x[n:].tolist(),scale=float(step),unscaled_six_jet=measured,
                physical_columns=ns,material_columns=nl)
