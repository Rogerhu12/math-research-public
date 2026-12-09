"""Directed moving-bowl world geometry, inherited initial diameter, terminal registered positions, both O(3) signs and the terminal curvature that a valid scale must respect."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from scipy.linalg import eigh
from flint import arb,ctx
from directed_terminal_point import J,a,mob,dot
from certify_full_marked_world_positions import sqrt_affine,frac
from directed_nonuniform_world_motion import shift
from directed_endpoint_grams import Charts
from independent_registered_wide_torus import Wide
from conformal_scale_window import coeff,normcap
from canonical_joint_normal import report


def cross(x,y):
    return np.array([x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)],dtype=object)

def unit(x):
    n=sum(v*v for v in x).sqrt()
    if not n>0:raise ArithmeticError('unresolved frame direction')
    return np.array([v/n for v in x],dtype=object)

class World:
    def __init__(self,p,t,base,data,quadratic):
        self.t=t;self.chart=Charts(p,t,base);self.data=data;self.quadratic=quadratic
        z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
        j=0 if t==0 else -1
        self.ridge=(z['normals'],z['levels'],z['widths'],z['control'][0,j]-z['control'][1,j])
        i=np.flatnonzero(data['tref']==t)
        if len(i)!=1:raise ArithmeticError('not a unique stored physical return')
        self.aff=sqrt_affine(data['affine'][i[0]]);self.b=list(map(a,data['mob'][j]));self.bank=[]
        for raw,co in zip(quadratic['centers'],quadratic['coefficients'][j].reshape(-1,5)):
            if not np.any(co):continue
            V=[self.unbent([J(x,u) for x,u in zip(raw,axis)]) for axis in ((1,0),(0,1))]
            T=np.array([[u.d for u in row] for row in V],dtype=object);n=unit(cross(*T));e=unit(T[0]);g=cross(n,e)
            v=np.array([(x+y)/a(2).sqrt() for x,y in zip(e,g)],dtype=object);origin=[w.x for w in V[0]]
            for c,u,h in zip(co,(e,g,v,e,g),(.135,.135,.135,.255,.255)):
                if c:self.bank.append((a(c),origin,u,a(h),n))
    def unbent(self,z):
        a0=shift(self.chart.eval_raw(z),*self.ridge)
        X=[sum(row*s for row,s in zip(a0,self.aff[:,j])) for j in range(3)]
        return mob(X,self.b)
    def actual(self,z):
        X=self.unbent(z);Y=list(X)
        for c,o,e,h,n in self.bank:
            d=[x-p for x,p in zip(X,o)];v=J(1)-dot(d,d)/(h*h)
            if v.x<=0:continue
            if not v.x>0:raise ArithmeticError(('quartic support seam',str(v.x)))
            q=dot(d,e);f=q*q*v*v*v*v*(c/2)
            Y=[y+f*k for y,k in zip(Y,n)]
        return Y
    def normal_curvature(self,q):
        T=[];H=[]
        for d in ((1,0),(0,1),(1,1)):
            W=self.actual([J(x,v) for x,v in zip(q,d)])
            T.append([v.d for v in W]);H.append([v.h for v in W])
        T=np.array(T[:2],dtype=object);H=np.array(H,dtype=object);g=T@T.T;N=unit(cross(*T));k=H@N
        B=np.array([[k[0],(k[2]-k[0]-k[1])/2],[(k[2]-k[0]-k[1])/2,k[1]]],dtype=object)
        mid=lambda m:np.array([[float(z.mid()) for z in row] for row in m])
        lam,U=eigh(mid(B),mid(g));d=np.array([a(np.rint(x*2**32)/2**32) for x in U[:,np.argmax(abs(lam))]],dtype=object)
        return abs(d@B@d)/(d@g@d)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=192
    z=np.load(p/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz')
    h=np.load(p/'localized_quadratic_world_patches_after_the_full_period_and_area_return.npz')
    info=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    if np.any(h['coefficients'][0]) or np.any(z['mob'][0]) or np.any(z['affine'][z['tref']==0]):raise ArithmeticError('initial world changed')
    ww=Wide(p);end=[];ch=None;strong=None;labels=None
    found=z['independent_focal_feet'];last=found[np.argsort(abs(found[:,0]-1))[:3],2:4]
    candidates=np.vstack((np.array([.09023416291029199,.2501694092407591]),last,h['held_feet'][np.argmax(h['held_feet'][:,0]),1:3]))
    for t in (0,1):
        shape=World(p,t,ww,z,h)
        X=[]
        for q in info['material_sites']:
            raw=shape.chart.end.layers([J(x) for x in q])
            X.append([v.x for v in shape.actual(raw)])
        end.append(X)
        if t:
            p2=[[v.x for v in shape.actual([J(x) for x in q])] for q in ((.30132786885245905,.543),(.8259180327868852,.9907611940298507))]
            ch=sum((x-y)**2 for x,y in zip(*p2)).sqrt()
            kval=[shape.normal_curvature(q) for q in candidates];j=int(np.argmax([float(v.mid()) for v in kval]))
            strong=kval[j];labels=candidates[j]
    cap=arb(2634433801231)/10**12;d0=arb(263131654)/10**8;need=cap*3/10
    requirements=[];rows=[]
    for rec in info['measures']:
        aa,bb,cc=coeff(*end,rec);det=cc*cc-bb*(aa-need*need)
        root=arb(0) if det<0 else ((cc+det.sqrt())/bb).upper();requirements.append(root)
        rows.append(dict(sign=rec['sign'],motion_quadratic=[str(aa),str(bb),str(cc)],larger_scale_root=str(root)))
    requirements.append((cap/ch).upper());gate=max(requirements)
    force=(d0*strong/10).lower()
    # Convex interpolation in time and unit vectors in space give a single
    # global Lipschitz certificate for the unscaled local ambient map.
    u=(1+arb(28).sqrt())/27;grad=u.sqrt()*(1-u)**3*(1+3*u)
    if not grad<arb(3)/8:raise ArithmeticError('quartic radial slope bound')
    width=[a(v) for v in [.135,.135,.135,.255,.255]*len(h['centers'])]
    lip=max(sum(abs(a(c))*r for c,r in zip(row,width)) for row in h['coefficients'])*grad
    oldR=arb(3031879565)/10**9
    affine=(1+arb(2).sqrt()*arb(42)/1000).sqrt()
    bmax=max(normcap(b) for b in z['mob']);clear=(1-oldR*affine*bmax).lower()
    if not clear>0:raise ArithmeticError('initial unscaled world pole not separated')
    result=dict(motion_quadratics=rows,unscaled_terminal_world_chord=str(ch),directed_normal_curvature=str(strong),
        actual_forward_material_label=labels.tolist(),minimum_terminal_scale_for_all_motion=str(gate),
        terminal_scale_forced_by_problem_reach=str(force),required_reach_certifies_both_motion_bounds=bool(force>gate),
        absolute_image_change_lower_if_terminal_reach=str(((force*ch-cap)/2).lower()),global_ambient_patch_lipschitz_upper=str(lip.upper()),
        global_positive_ambient_patch=bool(lip<1),complete_prior_Mobius_pole_clearance=str(clear),
        direction_shapes='actual terminal affine, special conformal, all moving quadratic frame vectors and signed endpoint scale')
    report(o,'directed-material-and-image-motion-for-the-physical-quadratic-world-recovery.json',result)
    print('true full quadratic world motion at the required terminal reach',result,flush=True)
if __name__=='__main__':main()
