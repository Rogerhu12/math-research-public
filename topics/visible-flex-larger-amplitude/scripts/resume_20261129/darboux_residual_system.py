"""Angular Darboux residual and actual common-material metric for a finite two-cap tilt."""
import math
import numpy as np
from scipy.linalg import solve
from scipy.spatial import cKDTree
import darboux_two_valley_material as m
import darboux_height_development as h


def tensor(r,p):
    return (r[:,None,:,None]*p[None,:,None,:]).reshape(len(r)*len(p),-1)


class Trial:
    def __init__(self,mat,spec,family):
        self.mat,self.spec,self.family=mat,spec,family
        # Include both central valleys, the true Euler insertion, both true collar
        # cut lines and dyadic wedge interiors, on top of the full radial grid.
        u=np.linspace(m.A,m.B,spec["train_radii"]+1)
        collar=[]
        for side in (-1,1):
            rim=m.A if side==-1 else m.B
            for n in range(m.FIRST[side],spec["train_dyadic"]+1):
                L=np.ldexp(m.L0,-n)
                collar.extend(rim-side*m.RHO[side]*L*np.array([.53,.73,.76,.97]))
        r=np.unique(np.r_[u,collar,mat.patch.grain(),np.linspace(.087,.204,16)])
        p=2*np.pi*(np.arange(spec["train_angles"])+.17)/spec["train_angles"]
        self.r,self.p=r,p
        R=np.repeat(r,len(p));self.R=R
        ee,ep=mat.metric(r);self.E=np.repeat(ee,len(p));self.Ep=np.repeat(ep,len(p))
        k=np.arange(spec["modes"]+1)
        co=np.cos(p[:,None]*k);op=-np.sin(p[:,None]*k)*k;opp=-co*k*k
        rb=h.radial_basis(r,spec,family)
        g,gp,gpp=h.weight(r,m.A+.009,m.B-.009)
        warped=h.angular(p,k,family)
        mats=[]
        for nr,np_,pa in ((1,0,co),(0,1,op),(2,0,co),(1,1,op),(0,2,opp)):
            big=tensor(rb[nr],warped[np_])
            z0=np.repeat([1-g,-gp,-gpp][nr],len(p)) if np_==0 else np.zeros(len(R))
            tails=[z0]
            for j in (2,3):
                tails.append((mat.modes[j-2](r,nu=nr)[:,None]*pa[:,j]).ravel())
            mats.append(np.column_stack((big,*tails)))
        self.jets=mats
        # Basis coefficients have dimensions of length. Use a physical length
        # scale before combining D and the graph/normal curvature residuals.
        self.energy=np.sqrt(np.mean((mats[0]/np.sqrt(self.E)[:,None])**2+
                                    (mats[1]/R[:,None])**2,axis=0)+1e-7)
        self.curvature_radius=spec["curvature_radius"]
        self.graph_floor=spec["chart_floor"]
        self.knotscale=spec["darboux_scale"]
        self.base=None

    def set_angle(self,theta):
        f=h.Height(self.mat,np.zeros(h.count(self.spec)),self.spec,self.family,theta)
        self.base=np.stack([q.ravel() for q in f.jet(self.r,self.p)[1:]])

    def values(self,z):
        u=self.base+np.stack([j@z for j in self.jets])
        p,q,P,Q,S=u;r=self.R;E=self.E;Ep=self.Ep
        b=Q-q/r
        D=P*S-b*b+r*p*P/E-Ep*(r+p*S-q*q/r)/(2*E)
        c=1-p*p/E-(q/r)**2
        cosine=np.sqrt(np.maximum(c,.02))
        a=(P-Ep*p/(2*E))/E
        d=b/(r*np.sqrt(E))
        e=(S+r*p/E)/(r*r)
        # Smooth upper bound by the Frobenius norm of the symmetric shape matrix.
        f=np.sqrt(a*a+2*d*d+e*e+1e-24)
        return (p,q,P,Q,S,b,D,c,cosine,a,d,e,f)

    def system(self,z,ref,jac):
        p,q,P,Q,S,b,D,c,cs,a,d,e,f=self.values(z)
        r,E,Ep=self.R,self.E,self.Ep;R=self.curvature_radius
        # The angularly complementary piece after the once-only inverse design is
        # recorded separately, while every full angular mode including the mean is solved.
        dr=D/self.knotscale
        gr=np.minimum(c-self.graph_floor,0.)*4
        kr=np.maximum(R*f/cs-1,0.)*.09
        norm=math.sqrt(len(r));mu=self.spec["predictor_weight"]
        rr=np.r_[dr/norm,gr/norm,kr/norm,mu*self.energy*(z-ref)]
        if not jac:return rr
        jp,jq,jP,jQ,jS=self.jets
        combine=lambda x,Q:x[:,None]*Q
        dD=(combine(r*P/E-.5*Ep*S/E,jp)+combine(2*b/r+Ep*q/(E*r),jq)+
            combine(S+r*p/E,jP)+combine(-2*b,jQ)+combine(P-.5*Ep*p/E,jS))
        dc=combine(-2*p/E,jp)+combine(-2*q/(r*r),jq)
        da=combine(1/E,jP)-combine(.5*Ep/(E*E),jp)
        dd=combine(1/(r*np.sqrt(E)),jQ)-combine(1/(r*r*np.sqrt(E)),jq)
        de=combine(1/(r*E),jp)+combine(1/(r*r),jS)
        df=(combine(a,da)+combine(2*d,dd)+combine(e,de))/f[:,None]
        dk=combine(R/cs,df)-combine(np.where(c>.02,R*f/(2*cs**3),0.),dc)
        J=np.vstack((dD/(norm*self.knotscale),combine(4*(gr<0)/norm,dc),
                    combine(.09*(kr>0)/norm,dk),np.diag(mu*self.energy)))
        return rr,J

    def optimize(self,z,theta):
        self.set_angle(theta)
        z=z.copy();ref=z.copy();hist=[];level=self.spec
        lm=level["initial_damping"]
        for it in range(level["iterations"]):
            err,J=self.system(z,ref,True);cost=float(err@err)
            scale=np.maximum(np.linalg.norm(J,axis=0),2e-6)
            B=J/scale;G=B.T@B;rhs=-B.T@err
            G.flat[::len(scale)+1]+=lm
            try:step=solve(G,rhs,assume_a="pos",check_finite=False)/scale
            except (ValueError,np.linalg.LinAlgError):
                lm*=10;hist.append([it,cost,0.,lm]);continue
            amount=min(1.,level["max_scaled_step"]/(np.linalg.norm(self.energy*step)+1e-30))
            accepted=0.
            for i in range(level["line_search"]):
                cand=z+amount*step
                cres=self.system(cand,ref,False);nc=float(cres@cres)
                if np.isfinite(nc) and nc<cost and np.min(self.values(cand)[7])>.008:
                    z=cand;accepted=amount;lm=max(lm*.55,1e-10);break
                amount*=.5
            if not accepted:lm=min(100.,lm*5)
            hist.append([it,cost,accepted,lm])
        vals=self.values(z);D=vals[6].reshape(len(self.r),len(self.p))
        stats=dict(cost=float(np.sum(self.system(z,ref,False)**2)),iterations=len(hist),
                   accepted_iterations=sum(q[2]>0 for q in hist),D_peak=float(np.max(abs(D))),
                   D_mean_peak=float(np.max(abs(np.mean(D,axis=1)))),
                   D_complement_peak=float(np.max(abs(D-np.mean(D,axis=1)[:,None]))),
                   min_graph=float(np.min(vals[7])),history=hist)
        return z,stats


def gram(j):
    a,b=j[...,1,:],j[...,2,:]
    return np.stack((np.sum(a*a,axis=-1),np.sum(a*b,axis=-1),np.sum(b*b,axis=-1)),axis=-1)


def relative(v,b):
    x,y,z=np.moveaxis(v-b,-1,0);e,f,g=np.moveaxis(b,-1,0);det=e*g-f*f
    if np.any(det<=1e-19):raise FloatingPointError("singular actual initial material Gram")
    tr=(x*g+z*e-2*y*f)/det
    rad=np.sqrt(np.maximum(0.,tr*tr-4*(x*z-y*y)/det))
    return .5*(abs(tr)+rad)


def actual_probe(dev,spec):
    rr=np.unique(np.r_[np.linspace(m.A,m.B,spec["probe_radii"]),dev.he.m.patch.grain(),m.CUT[-1],m.CUT[1]])
    vv=np.linspace(0,2*np.pi,spec["probe_angles"],endpoint=False)
    r,v=np.meshgrid(rr,vv,indexing="ij");r=r.ravel();v=v.ravel()
    E=dev.he.m.metric(r)[0];design=np.stack((E,0*r,r*r),axis=-1)
    initial=gram(dev.read(r,v));eps0=float(np.max(relative(initial,design)))
    rows=[]
    for t in np.linspace(0.,np.pi,spec["probe_phases"]):
        jets=dev.read(r,v-t)
        metric=gram(jets);en,fn,gn=metric.T;area=np.sqrt(np.maximum(en*gn-fn*fn,0.))
        if np.any(area<=1e-12):raise FloatingPointError("physical probe has singular tangent frame")
        n=np.cross(jets[:,1],jets[:,2])/area[:,None]
        l=(n*jets[:,3]).sum(axis=1);v12=(n*jets[:,4]).sum(axis=1);v22=(n*jets[:,5]).sum(axis=1)
        tr=(l*gn-2*v12*fn+en*v22)/area**2
        curv=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr**2-4*(l*v22-v12*v12)/area**2)))
        # Finite annulus charge for the actual points. The complete terminal pays
        # both caps, global normals/chords and whole spherical geometry independently.
        nodes=jets[:,0];ds,ix=cKDTree(nodes).query(nodes,k=min(12,len(nodes)))
        delta=nodes[ix[:,1:]]-nodes[:,None,:]
        chord=np.max(2*abs(np.sum(delta*n[:,None,:],axis=2))/np.maximum(ds[:,1:]**2,1e-24))
        rows.append([float(t),float(np.max(relative(metric,initial))),float(np.max(relative(metric,design))),
                     float(np.max(curv)),float(np.min(area/(r*np.sqrt(E)))),float(chord)])
    ar=np.asarray(rows)
    eps=float(ar[:,2].max())
    return dict(phase_rows=rows,columns=["phase","real_initial_gram","radial_design_gram","absolute_curvature","relative_area","nearby_ordered_normal_chord"],
                initial_to_design=eps0,design_triangle_bound=2*eps/(1-eps) if eps<1 else None,
                maximum_gram=float(ar[:,1].max()),maximum_design_gram=eps,
                maximum_curvature=float(ar[:,3].max()),minimum_area=float(ar[:,4].min()),
                maximum_nearby_normal_chord=float(ar[:,5].max()),max_D=dev.max_D,
                sampled_curvature_form=float(dev.max_curvform),sampled_development_bound=float(dev.sampled_estimate),
                min_chart=dev.min_chart,inner_centre=dev.center.tolist(),tilt=float(dev.theta))
