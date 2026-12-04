"""Join the rotated nonround disk and the marked negative shoulder by a complete annulus over two smooth-curvature mirrors."""
import numpy as np
from scipy.interpolate import BPoly
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as g
import r938_change_the_whole_larger_waist_height_graph_and_its_two_material_coordinates_under_true_principal_curvature_and_normal_support as forms

def log(q):
    v=q.a[0];return q.chain(np.log(v),1/v,-1/v**2)

def rotated_cap(S,h,H,cut,u):
    W=g.cap_six(S,h,H,cut,np.asarray(u)-np.pi/2)
    return W[...,[1,0,2]]*np.array([-1.,1.,1.])

def smooth5(x):return x.power(3)*(10+x*(-15+6*x))
def const(a):return g.Jet(a)

class Atlas:
    def __init__(self,left,right,curves,widths,weight,ellipse,length,P0,v0,K0,P1,v1,K1):
        self.edges=[left,right];self.curves=curves;self.L=length;self.widths=widths
        self.weight=weight;self.ellipse=ellipse
        def logjets(p,v,K):return [np.log(p),length*v/p,length**2*(-K-(v/p)**2)]
        self.clock=BPoly.from_derivatives([0.,1.],[logjets(P0,v0,K0),logjets(P1,v1,K1)])
        self.zends=np.array([[f.end[0,1],f.end[-1,1]] for f in curves])
        self.axends=[self.axes(g.Jet(float(i),1.,0.)) for i in (0,1)]
    def axes(self,x):
        vals,inv=np.unique(x.a[0],return_inverse=True);iv=inv.reshape(x.a[0].shape)
        out=[]
        for f in self.curves:
            X,T,A=f.six(vals*self.L)
            out.append([x.chain(X[iv,i],self.L*T[iv,i],self.L**2*A[iv,i]) for i in range(2)])
        return out
    def fraction(self,phi):
        v=phi.sin().power(2);return self.weight*v/(1+(self.weight-1)*v)
    def radial(self,axes,w):
        if self.ellipse:return -.5*log((1-w)/axes[0][0].power(2)+w/axes[1][0].power(2))
        return (1-w)*log(axes[0][0])+w*log(axes[1][0])
    def height(self,axes,w,l,r):
        terms=[(a[1]-z[0])/(z[1]-z[0]) for a,z in zip(axes,self.zends)]
        return l+(r-l)*((1-w)*terms[0]+w*terms[1])
    def rim_jets(self,j,phi):
        f=self.edges[j];w=self.fraction(phi);za=self.edges[0].z(phi);zb=self.edges[1].z(phi)
        # Lift individual radial derivatives of the two mirrors as scalar constants in phi.
        values=[]
        for axes in self.axends[j]:
            values.append([[float(v.a[k]) for k in (0,1,3)] for v in axes])
        z1=(zb-za)*((1-w)*values[0][1][1]/np.diff(self.zends[0])[0]+w*values[1][1][1]/np.diff(self.zends[1])[0])
        z2=(zb-za)*((1-w)*values[0][1][2]/np.diff(self.zends[0])[0]+w*values[1][1][2]/np.diff(self.zends[1])[0])
        # Compute the native log-radius interpolation and its x derivatives at an edge, keeping phi's own jet.
        ra=[a[0] for a in values]
        if self.ellipse:
            v=(1-w)/ra[0][0]**2+w/ra[1][0]**2
            vp=(1-w)*(-2*ra[0][1]/ra[0][0]**3)+w*(-2*ra[1][1]/ra[1][0]**3)
            vpp=sum(q*(6*b[1]**2/b[0]**4-2*b[2]/b[0]**3) for q,b in zip((1-w,w),ra))
            b0=-.5*log(v);b1=-.5*vp/v;b2=-.5*(vpp/v-(vp/v).power(2))
        else:
            b0=(1-w)*np.log(ra[0][0])+w*np.log(ra[1][0])
            b1=sum(q*b[1]/b[0] for q,b in zip((1-w,w),ra))
            b2=sum(q*(b[2]/b[0]-(b[1]/b[0])**2) for q,b in zip((1-w,w),ra))
        qz=f.logR_z(phi)
        return (f.logR(phi)-b0,qz*z1-b1,f.logR_zz(phi)*z1*z1+qz*z2-b2,z1,z2)
    def radial_graph(self,x,phi):
        w=self.fraction(phi);axes=self.axes(x);base=self.radial(axes,w)
        z=self.height(axes,w,self.edges[0].z(phi),self.edges[1].z(phi));t=smooth5(x)
        for j,e in enumerate(self.edges):
            d0,d1,d2,_,_=self.rim_jets(j,phi)
            b1,b2=g.correction(x,self.widths[j],j)
            base=base+(t if j else 1-t)*d0+b1*d1+b2*d2
        R=base.exp();return np.stack([(R*phi.cos()).a,(R*phi.sin()).a,z.a],axis=-1)
    def material_chart(self,x,u):
        l,r=self.edges;L=self.L;t=smooth5(x)
        phi=u+(1-t)*l.phase(u)+t*r.phase(u)
        for j,e in enumerate(self.edges):
            w1,w2=g.correction(x,.12,j);phi=phi+w1*L*e.phase_s(u)+w2*L**2*e.phase_ss(u)
        ab=[]
        for j,e in enumerate(self.edges):
            _,_,_,zx,zxx=self.rim_jets(j,phi)
            a=L*e.z_s(phi)/zx;d=(L*L*e.z_ss(phi)-zxx*a*a)/zx
            ab.append((a,d))
        (a,da),(b,db)=ab;wl,wr=.055,.055
        mid=(1-(wl*a+wr*b)/2-(wl**2*da-wr**2*db)/12)/(1-(wl+wr)/2)
        i0,i1=g.density_primitives(x,wl);j0,j1=g.density_primitives(1-x,wr)
        t=mid*x+(a-mid)*i0+da*i1+(b-mid)*(wr/2-j0)-db*(wr**2/12-j1)
        controls=np.stack([a.a[0],(a+wl*da/3).a[0],mid.a[0],(b-wr*db/3).a[0],b.a[0]])
        return t,phi,controls
    def read(self,x,u):
        xx,uu=np.meshgrid(x,u,indexing='ij');xs=xx.ravel();us=uu.ravel()
        X=g.Jet(xs,1.,0.);U=g.Jet(us,0.,1.)
        W=self.radial_graph(X,U);N,area,kap,ray=forms.eigensystem(W)
        t,p,d=self.material_chart(X,U);raw=self.radial_graph(g.Jet(t.a[0],1.,0.),g.Jet(p.a[0],0.,1.))
        Z=forms.pull(raw,t.a,p.a)
        P=np.exp(self.clock(xs));M=np.stack((Z[1]/self.L,Z[2]/P[:,None]),axis=1)
        ev=np.linalg.eigvalsh(M@M.transpose(0,2,1))
        sel=np.unravel_index(abs(kap).argmax(),kap.shape)[0];midx=np.unravel_index(abs(ev-1).argmax(),ev.shape)[0]
        sup=np.sum(W[0]*N,axis=1)
        return dict(curvature=float(abs(kap).max()),curvature_site=[float(xs[sel]),float(us[sel])],support=float(sup.min()),
               max_norm=float(np.linalg.norm(W[0],axis=1).max()),physical_min_area=float(area.min()),
               min_height_derivative=float(W[1,:,2].min()),min_radius=float(np.linalg.norm(W[0,:,:2],axis=1).min()),
               gram=float(abs(ev-1).max()),gram_site=[float(xs[midx]),float(us[midx])],eigenvalue_range=[float(ev.min()),float(ev.max())],
               least_label_jacobian=float((t.a[1]*p.a[2]-t.a[2]*p.a[1]).min()),least_density_control=float(d.min())),(W,Z,N,kap,ev)
