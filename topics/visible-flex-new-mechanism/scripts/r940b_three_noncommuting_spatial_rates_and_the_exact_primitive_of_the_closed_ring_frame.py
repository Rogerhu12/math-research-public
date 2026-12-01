"""Finite product of three spatial rotations and its exact scalar primitive along a material bend."""
import numpy as np
from itertools import product
from scipy.optimize import brentq
from r940b_global_material_slopes_for_the_two_metric_branches_of_a_bending_frame import SpectralBend
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def projector_axis(axis):
    a=np.asarray(axis,float);a=a/np.linalg.norm(a)
    P=np.outer(a,a)
    k=np.cross(a,np.eye(3)).T
    return [(.5*(np.eye(3)-P+1j*k),-1.),(P,0.),(.5*(np.eye(3)-P-1j*k),1.)]


class Frame:
    def __init__(self,axes,rates,e):
        terms=[projector_axis(a) for a in axes]
        table=list(product(*terms))
        self.freq=np.array([sum(s*w for (_,s),w in zip(row,rates,strict=True)) for row in table])
        self.M=np.stack([self.product(row) for row in table]);self.me=self.M@e
    @staticmethod
    def product(row):
        h=np.eye(3)
        for m,_ in row:h=h@m
        return h
    def value(self,t,s):
        f=self.freq*clock(t);x=np.asarray(s)-.5;arg=x[:,None]*f
        phase=np.exp(1j*arg)
        A=[np.einsum('nk,kij->nij',phase*(1j*f)**order,self.M,optimize=True).real for order in range(3)]
        F=np.einsum('nk,ki->ni',x[:,None]*np.exp(.5j*arg)*np.sinc(arg/(2.*np.pi)),self.me,optimize=True).real
        return A[0],A[1],A[2],F
    def chord(self,gain=1.):
        return (np.sinc(.5*gain*self.freq/np.pi)@self.me).real


def align_basis(e):
    y=np.eye(3)[np.argmin(abs(e))];y-=e*(y@e);y/=np.linalg.norm(y);return y,np.cross(e,y)


def safe_axis(e,v,backup):
    d=np.asarray(v,float);d=d-e*(d@e)
    if np.linalg.norm(d)<1e-9:d=backup.copy()
    return d/np.linalg.norm(d)


class ThreeAxis(SpectralBend):
    def __init__(self,material_anchors,spatial_anchors,source_labels,requested_length,rim,degree,axes,rates):
        self.labels=source_labels;self.rim=rim;self.degree=degree;self.cache={}
        p=np.asarray(material_anchors,float);delta=p[1]-p[0];self.ell=delta/np.linalg.norm(delta)
        self.u0=p[0]@self.ell;self.span=delta@self.ell;self.e2,self.e3=align_basis(self.ell)
        self.x0,self.x1=np.asarray(spatial_anchors,float);delta=self.x1[1]-self.x1[0]
        self.d=np.linalg.norm(delta);self.e=delta/self.d;self.center=self.x1.mean(axis=0);self.goal=requested_length
        if not 0.<self.rim<.5 or not 0.<self.goal<self.d:raise ValueError('the two measured end constraints are infeasible for this spine')
        self.axes=np.asarray(axes,float);self.axes/=np.linalg.norm(self.axes,axis=1)[:,None]
        self.base_rates=np.asarray(rates,float)
        template=Frame(self.axes,self.base_rates,self.e)
        def residual(t):return np.linalg.norm(template.chord(t))-self.goal/self.d
        prev=0.;r0=residual(0.);root=None
        for gain in np.linspace(.14,16.,96):
            r1=residual(gain)
            if r0*r1<=0.:
                root=brentq(residual,prev,gain);break
            prev=gain;r0=r1
        if root is None:raise ValueError('the selected spatial frame rates do not attain the measured terminal chord')
        self.rates=self.base_rates*root;self.frame=Frame(self.axes,self.rates,self.e)
    def rotated_velocity(self,source,U,t):
        u=U[:,0];Q,Qp,_,_=self.frame.value(t,u)
        arm=source[:,0]-self.center-self.d*(u[:,None]-.5)*self.e
        return np.einsum('nji,njk,nk->ni',Q,Qp,arm,optimize=True)
    def apply(self,Y,S,t,co):
        if t==0.:return Y
        u=self.coordinate(S,co);z=u[:,0]
        Q,Qp,Qpp,F=self.frame.value(t,z)
        arm=Y[:,0]-self.center-self.d*(z[:,None]-.5)*self.e
        act=lambda A,v:np.einsum('nij,nj->ni',A,v,optimize=True)
        v=act(Qp,arm);kin=act(Qpp,arm)-self.d*(Qp@self.e)
        out=np.empty_like(Y);out[:,0]=self.center+self.d*F+act(Q,arm)
        for i in (1,2):out[:,i]=act(Q,Y[:,i])+u[:,i,None]*v
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            out[:,k]=(act(Q,Y[:,k])+u[:,i,None]*act(Qp,Y[:,j])+u[:,j,None]*act(Qp,Y[:,i])
                       +u[:,k,None]*v+(u[:,i]*u[:,j])[:,None]*kin)
        return out
    def description(self):
        return dict(axes=self.axes,rates=self.rates,base_rates=self.base_rates,degree=self.degree,open_end_width=self.rim,
                    terminal_source_frame=self.x1,physical_endpoint_target=self.goal,
                    exact_spine_terminal_vector=self.d*self.frame.chord(),
                    unaltered_initial=True,continuous_curvature_and_embedding_verified=False)


@measured('B0_true_whole_latitude_projected_area_and_frame_axes_on_the_current_physical_material_chart')
def section_axes(point_reader,material_endpoints,spatial_endpoints):
    # The reference for these sections is the prescribed 0-coefficient latitude. The
    # reconstructed surface and its full metric are measured again at every fitted coordinate.
    direction=material_endpoints[1]-material_endpoints[0];direction/=np.linalg.norm(direction)
    a,b=align_basis(direction);e=spatial_endpoints[1]-spatial_endpoints[0];e/=np.linalg.norm(e)
    low=material_endpoints[0]@direction;delta=(material_endpoints[1]-material_endpoints[0])@direction
    c,d=align_basis(e);normals=[];records=[]
    for frac in (.22,.50,.78):
        cap=low+frac*delta;radius=np.sqrt(max(0.,1.-cap*cap))
        sums=[]
        for size in (48,77):
            p=2.*np.pi*np.arange(size)/size
            points=cap*direction+radius*(np.cos(p)[:,None]*a+np.sin(p)[:,None]*b)
            X=np.asarray(point_reader(points),float);A=.5*np.cross(X,np.roll(X,-1,axis=0)).sum(axis=0)
            sums.append(A)
        A=sums[-1];ax=safe_axis(e,np.cross(e,A),c);normals.append(ax)
        records.append(dict(material_fraction=frac,projected_polygon_area=sums,rotation_axis=ax))
    axis=np.asarray(normals)
    params=[(axis,(1.,1.35,.65)),(np.array([axis[0],-axis[1],axis[2]]),(1.,1.6,.70)),
            (np.array([c,(d+.25*e)/np.linalg.norm(d+.25*e),c]),(1.,.65,1.)),
            (np.array([d,(c+.4*e)/np.linalg.norm(c+.4*e),-d]),(1.,.8,.6))]
    return params,records
