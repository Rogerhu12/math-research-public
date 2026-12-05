"""The second physical control moves the hard cap vertically; its primitive is constant on the upper collar."""
import numpy as np
from scipy.optimize import brentq
from scipy.sparse.linalg import spsolve
import r939_change_the_complete_marked_spindle_cap_anisotropy_by_a_globally_invertible_triangular_map_of_space_and_differentiate_its_full_two_jet as cap
import r939_close_both_the_true_area_and_scalar_capacity_by_two_physical_vertical_speed_profiles_that_translate_the_actual_upper_cap as pose


class Lift:
    def __init__(self,lo,hi):
        self.lo,self.hi=lo,hi
    def table(self,z):
        t=np.clip((z-self.lo)/(self.hi-self.lo),0.,1.)
        v=t**4*(35+t*(-84+t*(70-20*t)))
        d=140*t**3*(1-t)**3/(self.hi-self.lo)
        d2=420*t**2*(1-t)**2*(1-2*t)/(self.hi-self.lo)**2
        return np.stack((v,d,d2))[:,:,None]


class AreaSlice:
    def __init__(self,mesh_archive,form,world,chart_to_material,replacement,lift,area_target):
        self.data,self.form=mesh_archive,form
        self.chart=replacement.bind(world)
        self.J=chart_to_material
        self.lift=lift;self.target=area_target
        self.mesh=None;self.h=None;self.base=None
        self.bd=None;self.free=None

    def at(self,h):
        if h==self.h:return
        self.h=h
        self.base=self.chart.read(h)
        self.table=self.lift.table(self.base['X'][:,2])
        self.mesh=pose.Mesh(self.data,self.J@self.base['T'],self.form,self.table)
        if self.bd is None:
            self.bd=np.r_[self.mesh.zlower,self.mesh.zupper]
            self.free=np.arange(self.mesh.na,self.mesh.n-self.mesh.na)

    def area(self,h,l):
        self.at(h)
        return self.mesh.area_read(np.array([l]))

    def close(self,h,lo,hi):
        a=self.area(h,lo)-self.target;b=self.area(h,hi)-self.target
        if a==0:return lo
        if b==0:return hi
        if a>0 or b<0:return None
        return brentq(lambda l:self.area(h,l)-self.target,lo,hi,xtol=1e-12)

    def scalar(self,h,l):
        self.at(h)
        if h==self.chart.model.h0 and l==0:
            return float(self.form['upper'][0,0]),self.form['primal'][:,0]
        K,_=self.mesh.assembly(np.array([l]))
        v=np.zeros(self.mesh.n)
        v[self.bd]=self.mesh.P[:,0]
        v[self.free]=spsolve(K[self.free][:,self.free],-K[self.free][:,self.bd]@v[self.bd])
        return float(v@(K@v)),v

    def actual(self,h,l):
        self.at(h)
        return pose.vertical_state(self.base,self.table,np.array([l]))

    def all_forms(self,h,l):
        self.at(h)
        return self.mesh.optimized(np.array([l]),force=h!=self.chart.model.h0 or l!=0)

    def differential(self,h,l):
        self.at(h)
        _,u=self.scalar(h,l)
        F,dF=self.chart.read(h,True)
        Y=self.actual(h,l)
        T=self.J@Y['T']
        ht=dF['T'].copy();H=dF['X'][:,2]
        gv,gd,gdd=self.table[:,:,0]
        ht[:,:,2]=(1+l*gd)[:,None]*dF['T'][:,:,2]+(l*gdd*H)[:,None]*F['T'][:,:,2]
        lt=np.zeros_like(ht);lt[:,:,2]=gd[:,None]*F['T'][:,:,2]
        dh,dl=self.J@ht,self.J@lt
        G=T@T.transpose(0,2,1);inv=np.linalg.inv(G);d=np.sqrt(np.linalg.det(G))
        grad=np.einsum('ti,tij->tj',u[self.mesh.tri],self.mesh.grad)
        grad=np.repeat(grad,self.mesh.nq,axis=0);aff=np.einsum('nij,nj->ni',inv,grad)
        norm=np.einsum('ni,ni->n',aff,grad)
        SA=(self.mesh.weight*d)[:,None,None]*(inv@T)
        SC=2*((self.mesh.weight*d)[:,None,None]*(.5*norm[:,None,None]*inv-aff[:,:,None]*aff[:,None,:]))@T
        area=np.array([np.sum(SA*dh),np.sum(SA*dl)])
        energy=np.array([np.sum(SC*dh),np.sum(SC*dl)])
        if area[1]<=0:raise ArithmeticError('Rigid upper height fails the positive area derivative')
        return dict(area=area,capacity=energy,capacity_along_area=energy[0]-energy[1]*area[0]/area[1],
                    height_along_area=-area[0]/area[1],determinant=area[0]*energy[1]-area[1]*energy[0])

