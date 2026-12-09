"""Direct both orthogonal-component bounds on the new harmonic material chart.

The old endpoint shapes remain, but every chosen label is inverted in the
new dyadic chart, advanced through the old exact anchored shears, and
evaluated in the true parallel/affine endpoint geometry.
"""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
from scipy.optimize import linprog
from flint import arb,arb_mat,ctx
from registered_harmonic_balanced import inverse,points,PhysicalWorld,WORK,HARM,Q
from anchored_positive_physical_pairs import cardinal,Anchors
from certify_complete_areas_and_material_motion import quadratic
from true_changed_terminal_and_parallel_motion import ev

def ar(x):
    f=F(x);return arb(f.numerator)/f.denominator

def interp(C,q):
    a=cardinal(q[0],C.shape[0]);b=cardinal(q[1],C.shape[1])
    return sum(x*y*C[i,j] for i,x in a for j,y in b)

def bound(C):
    # Spatial Lipschitz bound of one scalar spline in flat unit coordinates.
    return sum(C.shape[i]*max(abs(v) for v in (np.roll(C,-1,axis=i)-C).ravel()) for i in (0,1))

def sparse(X,Y,weights):
    M=np.c_[np.ones(len(X)),X,Y,np.sum(X*X,axis=1),np.sum(Y*Y,axis=1),
            (X[:,:,None]*Y[:,None,:]).reshape(-1,9)]
    r=linprog(np.zeros(len(X)),A_eq=M.T,b_eq=weights@M,bounds=(0.,None),method='highs')
    if not r.success:return weights
    return np.maximum(r.x,0.)

def root(C,approx,target,lip):
    # Signed lattice ambiguity is resolved using a nearest integer to
    # the computed exact residual. Either lift is valid on the flat torus.
    residual=[]
    for j in range(2):
        p=F(float(approx[j]))+interp(C[...,j],approx)-target[j]
        p-=round(p);residual.append(abs(p))
    r=lip*sum(residual)
    if r>F(1,100000):raise ArithmeticError('large certified harmonic inverse residual')
    return np.asarray(approx,float),r

def advance(layer,state):
    ax,C,L=layer;mid,rad=state
    val=F(float(mid[ax]))+interp(C,mid);val%=1
    m2=mid.copy();m2[ax]=float(val)
    return m2,(1+L)*rad+abs(val-F(float(m2[ax])))

def main():
    ctx.prec=224;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    fit=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    raw=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    rows=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')['controls']
    mass=json.loads((p/'true_larger_fixed_area_released_initial_torus_and_its_actual_registered_motion.json').read_text())
    dd=F(57,5000);d1=F(float(rows[-1,5]));A=arb(mass['prescribed_area'])-2*ar(dd)*arb(mass['parameter_normal_mean_integrals'][0][1])
    S=(A/arb(mass['parameter_normal_mean_integrals'][1][0])).sqrt()
    a,b,c,d,e=[ar(float(v)) for v in rows[-1,:5]];q2=arb(2).sqrt();q6=arb(6).sqrt()
    P=arb_mat([[a/q2+b/q6,c/q2,d/q2],[c/q2,-a/q2+b/q6,e/q2],[d/q2,e/q2,-2*b/q6]])
    L=P.exp();L=np.array([[L[i,j] for j in range(3)] for i in range(3)],object)
    # The preceding directed result allows every exact terminal area factor
    # in this closed interval, which is independent of the new registration.
    slo,shi=ar(F('0.99584932')),ar(F('1.00557432'))
    D=ar(F('2.65521983'));r=ar(F('0.263241983'))
    n,m=WORK;zz=points(WORK);tr=fit['shift'][-1];weights=fit['motion_weights']
    w=PhysicalWorld(p);xy=[];qapprox=[];ctr=[]
    for j,t in [(0,0.),(-1,1.)]:
        C=fit['control'][j];cf=C.astype(float)/Q
        q,_,_=inverse(cf,zz+t*tr);w.at(t);xy.append(w.world(q)[0]);qapprox.append(q)
        ctr.append(np.vectorize(lambda v:F(int(v),Q),otypes=[object])(C))
    measures=[sparse(*xy,row) for row in weights]
    ids=np.flatnonzero(np.maximum.reduce(measures)>1e-13)
    if len(ids)>80:raise ArithmeticError('unexpected nonsparse endpoint measures')
    mark=np.load(p/'exactly_anchored_material_shears_and_one_endpoint_midpoint_tensor_on_the_positive_physical_pairs.npz')
    anc=Anchors(p);layers=[]
    for ax,num,old in zip(mark['axes'],mark['free_numerators'],mark['decimal_controls']):
        c=np.zeros(anc.M.shape[1],object)
        c[anc.free]=[F(int(v),int(mark['denominator'])) for v in num]
        c[anc.piv]=anc.R@c[anc.free];c=c.reshape(old.shape)
        if np.max(abs(np.asarray(c,float)-old))>2e-12:raise ArithmeticError('wrong rational old shear')
        layers.append((int(ax),c,bound(c)))
    pos=[];errors=[];maxqr=F(0)
    for j in range(2):
        C=ctr[j];df=[]
        # A coarse global operator norm from the four integer first
        # differences combined with the old full all-time determinant.
        for i in (0,1):
            for k in (0,1):
                df.append(int(i==k)+C.shape[i]*max(abs(v) for v in (np.roll(C[...,k],-1,axis=i)-C[...,k]).ravel()))
        invlip=sum(df)/F(50563819036,68719476736)
        K=raw['controls'][0 if j==0 else -1];den=int(raw['denominator'])
        rawlip=sum(F(K.shape[i]*int(np.abs(np.roll(K,-1,axis=i)-K).max()),den)*3 for i in (0,1))
        gamma=arb(1) if j==0 else S
        # For the area-normalized original surface, |dn|<=|dX|/r.
        poslip=gamma*ar(rawlip)*(1+ar(dd if j==0 else abs(d1))/r)
        if j:poslip*=sum(sum(abs(v) for v in row) for row in L)
        vx=[];ee=[]
        for i in ids:
            a,b=divmod(int(i),m);target=[F(a,n),F(b,m)]
            if j:target=[v+F(float(s)) for v,s in zip(target,tr)]
            # All integer controls and target values are exact. Keep the
            # actual dyadic endpoint translation from the defining archive.
            state=root(C,qapprox[j][i],target,invlip)
            if j:
                for layer in layers:state=advance(layer,state)
            q,qr=state;maxqr=max(maxqr,qr)
            X,N=[np.array(v,object) for v in ev(K,den,q,[])]
            x=X-ar(dd)*N if not j else L@(S*X-ar(d1)*N)
            mid=np.array([ar(float(v.mid())) for v in x],object)
            err=sum((a-b).abs_upper() for a,b in zip(x,mid))+(poslip*ar(qr)).upper()
            vx.append(mid);ee.append(err)
        pos.append(np.array(vx,object));errors.append(np.array(ee,object))
    out=[];we=[];signs=[1,-1]
    for sign,wt in zip(signs,measures):
        q=wt[ids].copy();ii=np.flatnonzero(q>1e-13);qq=q[ii]
        rr=dict(labels=ii.tolist(),weights=qq.tolist(),sign=sign)
        A,B,C=quadratic(*pos,rr)
        if slo*B>C:val=A+slo*slo*B-2*slo*C
        elif shi*B<C:val=A+shi*shi*B-2*shi*C
        else:val=A-C*C/B
        wa=np.array([ar(float(v)) for v in qq],object);wa=wa/sum(wa)
        sq=sum(wa*(errors[0][ii]+shi*errors[1][ii])**2)
        eps=sq.upper().sqrt()
        if not (val>0 and eps<ar(F(1,10))):
            raise ArithmeticError(('signed interval inputs',sign,[str(v) for v in (A,B,C,slo,shi,val,eps,S,wa.sum())]))
        out.append(str(((val.sqrt()-eps)/D).lower()));we.append(len(ii))
    z=dict(union_sites=len(ids),sites_per_component=we,exact_determinant_lower='50563819036/68719476736',
           signed_over_initial_diameter=out,largest_material_position_radius=float(maxqr),
           endpoint_scale_bounds=['0.99584932','1.00557432'],true_signed_motion=all(arb(v)>ar(F(3,10)) for v in out))
    print('actual harmonic materials strict signed motion on the whole parallel',z,flush=True)
    (o/'directed_both_signed_motion_on_the_new_harmonic_registration.json').write_text(json.dumps(z))
if __name__=='__main__':main()
