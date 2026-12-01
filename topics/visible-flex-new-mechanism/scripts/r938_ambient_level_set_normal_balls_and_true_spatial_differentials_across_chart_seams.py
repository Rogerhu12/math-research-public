"""Paired normal-ball differentials across material chart seams of the coherent rounded sphere."""
from fractions import Fraction as Q
from functools import lru_cache
from math import sqrt
import numpy as np
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import L,W,R,SIGMA,SCALE
from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import position,axial_displacement,equal_base,partition
from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import changed_width
from r938_all_material_charts_and_cap_frames_of_the_coherent_reversed_strong_sphere import static_fields
from r938_actual_compact_initial_positions_and_whole_quadratic_material_modes import poly_fields
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import frames
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import functions

def dyad(z):return Q.from_float(float(z))

def hinge2(x):
    sig=dyad(SIGMA)
    if x<=0:return Q(0),Q(0),Q(0)
    if x>=sig:return x*x-sig*x+2*sig*sig/7,2*x-sig,Q(2)
    z=x/sig
    return (sig*sig*z**5*(1-z+2*z*z/7),sig*z**4*(5-6*z+2*z*z),
            z**3*(20-30*z+12*z*z))

def level(p):
    u,y,h=p;a,da,dda=hinge2(abs(u)-dyad(L)/2);b,db,ddb=hinge2(abs(y)-dyad(W))
    return (h*h+a+b-dyad(R)**2,(da*((u>0)-(u<0)),db*((y>0)-(y<0)),2*h),(dda,ddb,Q(2)))

@lru_cache(maxsize=512)
def material_point(label,bits=256):
    axis,side,x,y=label
    if axis not in (0,1,2) or side not in (-1,1) or max(abs(x),abs(y))>1:raise ValueError('invalid face ray')
    j,k=[z for z in range(3) if z!=axis]
    v=[Q(0)]*3;v[axis]=side*dyad(SCALE[axis]);v[j]=dyad(x)*dyad(SCALE[j]);v[k]=dyad(y)*dyad(SCALE[k])
    lo=Q(0);hi=Q(2)
    if level(tuple(hi*z for z in v))[0]<=0:raise ArithmeticError('material level does not bracket this label')
    for _ in range(bits):
        m=(lo+hi)/2;f=level(tuple(m*z for z in v))[0]
        if f<0:lo=m
        else:hi=m
    p=tuple((lo+hi)*z/2 for z in v)
    return tuple(v),p,max(abs(z) for z in v)*(hi-lo)/2

def cofactor(J):
    return np.stack([np.cross(J[:,(i+1)%3],J[:,(i+2)%3]) for i in range(3)],axis=1)

def unit_seed(points,dirs):
    M=np.zeros((len(points),6,3));M[:,0]=points;M[:,1]=dirs
    return M

@lru_cache(maxsize=4)
def gauss(n):
    if n not in (4,8,16):raise ValueError('unsupported line integral order')
    return np.polynomial.legendre.leggauss(n)

class Ambient:
    def __init__(self,source,compact,origin,additional,radius):
        self.source=source;self.compact=compact;self.origin=origin
        self.extra=frames(additional) if additional else [];self.radius=radius
    def static(self,M):
        ref=position(M,0.);ax=axial_displacement(M);lat=changed_width(M)
        fixed=static_fields(M,ref,self.source)
        base=equal_base(ref,ax,lat,1.);original=position(M,1.)
        compact=base+fixed@self.compact[:-3]+(original-base)@self.compact[-3:]
        parts=[fixed,poly_fields(compact,self.origin)]
        if self.extra:parts.append(functions(M,self.extra,self.radius))
        return M,ref,ax,lat,np.concatenate(parts,axis=2)
    def physical(self,S,t,q):
        M,ref,ax,lat,fixed=S
        base=equal_base(ref,ax,lat,t)
        B=np.concatenate((fixed,position(M,t)-base),axis=2)
        if B.shape[2]!=len(q):raise ValueError('ambient directional labels and actual coefficient matrix disagree')
        return base+B@q,B
    @lru_cache(maxsize=96)
    def setup_pair(self,one,two,order):
        ray,p,ep=material_point(one);ray2,q,eq=material_point(two)
        collinear=all(ray[i]*ray2[j]==ray[j]*ray2[i] for i in range(3) for j in range(i))
        if collinear and sum(x*y for x,y in zip(ray,ray2))>0:
            if one==two:return None
            return dict(one_material_point=True,first_ray=list(map(str,ray)),second_ray=list(map(str,ray2)))
        for bits in (256,512,1024,2304):
            if bits!=256:
                _,p,ep=material_point(one,bits);_,q,eq=material_point(two,bits)
            d=tuple(b-a for a,b in zip(p,q));r2=sum(v*v for v in d)
            fp,nu,_=level(p);fq=level(q)[0]
            if r2>0 and 100*(ep+eq)<max(map(abs,d)) and abs(fq-fp)<=Q(1,10**9)*r2:break
        else:raise ArithmeticError('ray enclosures or the level remainder do not distinguish this ordered pair')
        largest=max(map(abs,d));direction=np.array([float(z/largest) for z in d])
        magnitude=np.linalg.norm(direction);e=direction/magnitude
        length=float(largest)*magnitude
        # Exactly integrate the defining function Hessian along the line; retain the
        # separately known nonzero residual of the two actual rational midpoint coordinates.
        flux=sum(n*x for n,x in zip(nu,d))/r2
        level_edge=(fq-fp)/r2
        # All integral nodes use the same material chord. Split every longitudinal
        # primitive or level hinge and every clipped Cartesian cap window crossed.
        cuts={Q(0),Q(1)}
        def breaks(i,values):
            if d[i]:
                for v in values:
                    s=(v-p[i])/d[i]
                    if 0<s<1:cuts.add(s)
        ax=[v for a,b,*_ in partition() for v in (a,b)]
        for i,a in ((0,dyad(L)/2),(1,dyad(W))):
            breaks(i,(-a-dyad(SIGMA),-a,a,a+dyad(SIGMA)))
        breaks(0,ax+[s*z for s in (-1,1) for z in (dyad(.315),dyad(.315)+dyad(.046),dyad(L)/2-dyad(.14),dyad(L)/2)])
        breaks(1,[-dyad(W),dyad(W),-dyad(.018),-dyad(.018)+dyad(.036)])
        breaks(2,[dyad(.065),dyad(.065)+dyad(.025)])
        nodes,weights=gauss(order);ss=[];ww=[];points=[]
        cc=sorted(cuts)
        for lo,hi in zip(cc,cc[1:]):
            for v,w in zip(nodes,weights):
                s=lo+(hi-lo)*(1+dyad(v))/2
                points.append([float(a+s*z) for a,z in zip(p,d)])
                ss.append(float(s));ww.append(float(hi-lo)*w/2)
        ep0=np.array(list(map(float,p)))
        source_seeds=self.static(unit_seed(np.tile(ep0,(3,1)),np.eye(3)))
        line_seeds=self.static(unit_seed(np.asarray(points),np.tile(e,(len(points),1))))
        return dict(one_material_point=False,source_seeds=source_seeds,line_seeds=line_seeds,nu=np.array(list(map(float,nu))),
            source_flux=float(flux),level_residual_over_length2=str(level_edge),exact_integrated_level_hessian=str(level_edge-flux),
            bits=bits,point_errors=list(map(str,(ep,eq))),length=length,squared_chord=str(r2),weights=np.array(ww),times=np.array(ss),panels=len(cc)-1)
    def pair(self,one,two,t,q,tau,order=8):
        data=self.setup_pair(tuple(one),tuple(two),order)
        if data is None or data['one_material_point']:return None
        X,B=self.physical(data['line_seeds'],t,q);sY,sB=self.physical(data['source_seeds'],t,q)
        # At the source repeated p three times differentiates along e0,e1,e2.
        J=sY[:,1].T;basis_grad=sB[:,1].T
        cof=cofactor(J);nu=data['nu'];c=cof@nu;cn=np.linalg.norm(c)
        if not np.isfinite(cn) or cn<=0:raise ArithmeticError('source tangent map lacks a resolved normal')
        det=float(J[:,0]@cof[:,0]);w=data['weights'];z=w*(1-data['times'])
        U=w@X[:,1];V=z@X[:,3];bu=w@B[:,1];bv=z@B[:,3]
        F=data['source_flux']
        # For the selected rational points the exact corrected Taylor term is det*F.
        I=float(c@V+det*F)
        ddet=basis_grad@cof.T
        dc=np.zeros((len(q),3,3))
        for k in range(3):
            j,l=(k+1)%3,(k+2)%3
            dc+=nu[k]*(basis_grad[:,j,None,None]*np.cross(np.eye(3),J[:,l])[None]+
                       basis_grad[:,l,None,None]*np.cross(J[:,j],np.eye(3))[None])
        cn_grad=dc@(c/cn);dI=dc@V+bv[:,None]*c+ddet*F
        speed2=float(U@U);frozen=cn*max(speed2,1.e-16)
        unsigned=cn*speed2;dunsigned=cn_grad*speed2+2*cn*bu[:,None]*U
        rows=[]
        for sg in (-1,1):
            # Positive cost is a violation. The denominator stays fixed for these differential rows.
            cost=(sg*2*tau*I-unsigned)/frozen
            grad=(sg*2*tau*dI-dunsigned)/frozen
            rows.append((float(cost),grad))
        meta=dict(source=list(one),target=list(two),geometric_time=float(t),physical_time=float(1.-t),order=order,material_bisection_bits=data['bits'],
            panels=data['panels'],estimated_material_chord_length=data['length'],exact_midpoint_chord_squared=data['squared_chord'],coordinate_radii=data['point_errors'],
            level_residual_over_length2=data['level_residual_over_length2'],signed_costs=[v for v,_ in rows],
            frozen_scale=frozen,cofactor_norm=float(cn),normalized_cofactor=(c/cn).tolist(), average_tangent_norm=float(np.sqrt(speed2)),
            average_tangent_squared=speed2,signed_physical_projection_per_material_length_squared=I/cn)
        return rows,meta

def select_pairs(meshes,q,weights,times,tau):
    pairs={}
    for t in times:
        w=weights(float(t));coef=np.einsum('i,ijk->jk',w,q,optimize=True);seen=set();picked=[]
        for m in meshes:
            m.select(t);_,packet=m.sample(np.stack((coef,np.zeros_like(coef))),1.,tau)
            y=packet[0];rows=packet[7];chosen=0
            for _,i,j,sign in rows:
                if i<0 or j<0 or i>=len(y) or j>=len(y):continue
                p=tuple(m.labels[i]);v=tuple(m.labels[j])
                if p==v or (p,v) in seen:continue
                if np.linalg.norm(m.material[i,0]-m.material[j,0])>.24:continue
                seen.update(((p,v),(v,p)));picked.extend(((p,v),(v,p)))
                chosen+=1
                if chosen==2:break
        pairs[float(t)]=picked
    return pairs

def evaluate_pairs(model,q,weights,pairs,tau,order,with_rows=False):
    cuts={};notes=[]
    for t,chain in pairs.items():
        rows=[];coef=np.einsum('i,ijk->jk',weights(t),q,optimize=True)
        for one,two in chain:
            out=model.pair(one,two,t,coef,tau,order)
            if out is None:continue
            val,read=out
            if not np.isfinite(read['signed_costs']).all():raise ArithmeticError('nonfinite ambient signed contact')
            if with_rows:rows.extend(val)
            notes.append(read)
        cuts[t]=rows
    return cuts,notes

def check_delta(model,q,weights,pairs,tau,delta):
    # Divide both finite differences by the original conditioning factor.
    for t,chain in pairs.items():
        c=np.einsum('i,ijk->jk',weights(t),q,optimize=True);d=np.einsum('i,ijk->jk',weights(t),delta,optimize=True)
        if not np.any(d):continue
        for one,two in chain:
            base=model.pair(one,two,t,c,tau,8)
            if base is None:continue
            rows,meta=base
            pred=np.array([np.sum(g*d) for _,g in rows]);diff=[]
            for h in (2.e-5,1.e-5):
                a,ma=model.pair(one,two,t,c+h*d,tau,8)
                b,mb=model.pair(one,two,t,c-h*d,tau,8)
                g=np.array([(x[0]*ma['frozen_scale']-y[0]*mb['frozen_scale'])/(2*h*meta['frozen_scale']) for x,y in zip(a,b,strict=True)])
                diff.append(dict(step=h,measured=g.tolist(),absolute_difference=abs(g-pred).tolist()))
            return dict(source=list(one),target=list(two),physical_time=1.-t,analytic_direction=pred.tolist(),central_differences=diff)
    return dict(no_active_distinct_moving_pair=True)
