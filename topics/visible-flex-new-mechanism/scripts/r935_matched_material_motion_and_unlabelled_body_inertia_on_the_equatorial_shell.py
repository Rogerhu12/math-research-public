"""Matched material displacement after quotienting translations, rotations and reflections; separate unlabelled body invariant."""
from fractions import Fraction
import numpy as np

from r912_entire_displaced_and_folded_closed_shell_observations import MARKS
from r935_shallow_stationary_relief_for_reach_one_tenth import CENTER,RADIUS,HEIGHT
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import parameters


from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def material_displacement(X,Y,settings):
    if X.shape!=Y.shape or X.ndim!=2 or X.shape[1]!=3 or not np.isfinite(X+Y).all():
        raise ValueError('inconsistent labelled Cartesian positions')
    n=len(X);fields=np.column_stack((X,Y,Y-X));ids=np.unique(np.r_[fields.argmax(axis=0),fields.argmin(axis=0),
                              np.linspace(0,n-1,min(n,settings['initial_points']),dtype=int)])
    best=[None,None];upper=[None,None]
    for _ in range(settings['exchanges']+1):
        z=registration(X[ids],Y[ids],rounds=settings['weight_iterations'])
        extra=[]
        for i,component in enumerate(z['components']):
            R=component['upper_rotation'];t=component['upper_translation']
            full=np.linalg.norm(Y-X@R.T-t,axis=1);j=int(np.argmax(full));extra.append(j)
            if upper[i] is None or full[j]<upper[i]['upper']:
                upper[i]=dict(upper=float(full[j]),vertex=j,rotation=R.tolist(),translation=t.tolist())
            l=float(np.sqrt(max(0.,component['lower_squared'])))
            if best[i] is None or l>best[i]['lower']:
                best[i]=dict(lower=l,parity=component['parity'],vertices=ids[component['indices']].tolist(),
                  weights=component['weights'].tolist(),rotation=component['rotation'].tolist(),
                  translation=component['translation'].tolist(),covariance=component['covariance'].tolist(),
                  nuclear_majorant=component['nuclear_majorant_P'].tolist(),singular_values=component['singular_values'].tolist())
        add=np.setdiff1d(extra,ids)
        if not len(add):break
        ids=np.r_[ids,add]
    return dict(lower=min(k['lower'] for k in best),upper_on_entire_finite_label_set=min(k['upper'] for k in upper),
                components=best,upper_components=upper,same_material_vertex_count=n,
                continuous_surface_enclosure=False,rigid_group='O(3) and translations')


def certificate_derivative(X,Y,info):
    ids=np.asarray(info['vertices'],int);weights=np.asarray(info['weights'])
    R=np.asarray(info['rotation']);t=np.asarray(info['translation'])
    r=Y.Y[ids,0]-X.Y[ids,0]@R.T-t
    if info['lower']<1e-14:return np.zeros(X.surface.basis.count)
    J0=X.columns(ids)[:,:,0];J1=Y.columns(ids)[:,:,0]
    return np.einsum('n,nj,naj->a',weights,r,J1-J0@R.T,optimize=True)/info['lower']



def squared_binary_lower(X,Y,info):
    """Outward lower bounds for the literal sampled doubles over the entire orthogonal group."""
    Q=Fraction.from_float
    def mat3(data):return [[Q(float(v)) for v in row] for row in data]
    def det(a):
        return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
                +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
    results=[]
    for obj in info['components']:
        ids=obj['vertices'];w=[Q(float(x)) for x in obj['weights']];sw=sum(w)
        if sw<=0 or min(w)<0:raise ArithmeticError('invalid nonnegative least-squares witness')
        w=[a/sw for a in w];x=mat3(X[ids]);y=mat3(Y[ids]);P=mat3(obj['nuclear_majorant'])
        P=[[(P[i][j]+P[j][i])/2 for j in range(3)] for i in range(3)]
        determinant=det(P)
        if min(P[0][0],P[0][0]*P[1][1]-P[0][1]**2,determinant)<=0:
            results.append(dict(usable=False,reason='rational nuclear majorant is not positive definite'));continue
        bx=[sum(v*a[j] for v,a in zip(w,x,strict=True)) for j in range(3)]
        by=[sum(v*a[j] for v,a in zip(w,y,strict=True)) for j in range(3)]
        C=[[sum(v*a[i]*b[j] for v,a,b in zip(w,y,x,strict=True))-by[i]*bx[j] for j in range(3)] for i in range(3)]
        moment=(sum(v*(sum(t*t for t in a)+sum(t*t for t in b)) for v,a,b in zip(w,x,y,strict=True))
                -sum(a*a for a in bx)-sum(b*b for b in by))
        pinv=[[(P[(j+1)%3][(i+1)%3]*P[(j+2)%3][(i+2)%3]-P[(j+1)%3][(i+2)%3]*P[(j+2)%3][(i+1)%3])/determinant
               for j in range(3)] for i in range(3)]
        square=moment-sum(P[i][i] for i in range(3))-sum(C[k][i]*C[k][j]*pinv[j][i] for i in range(3) for j in range(3) for k in range(3))
        scale=2**100;lo=Fraction(max(0,(square*scale).__floor__()),scale)
        results.append(dict(usable=True,squared_lower=str(lo),derived_from_component=obj['parity']))
    vals=[Fraction(r['squared_lower']) for r in results if r['usable']]
    return dict(squared_lower=str(max(vals,default=Fraction(0))),records=results,
         exact_for='listed dyadic material positions, arbitrary real rotations, reflections and translations',
         position_interpolation_or_ideal_surface_error_enclosed=False,whole_diameter_upper_enclosed=False)

def cap_moments():
    out=[]
    for sign in (1,-1):
        mass=np.pi*RADIUS**2*HEIGHT/5
        m=mass*np.array([CENTER+RADIUS/(4*12),0.])
        for x,y,index in MARKS:
            if (index==4)==(sign==-1):
                v=np.pi*.002**2*1e-15/(3+index/8);mass+=v;m+=v*np.array([x,y])
        out.append((mass,m))
    return out


def invariant(S,cloud,phases):
    xyz=cloud.Y[:,0].copy();start=(2*cloud.nr-1)*cloud.np
    count=len(cloud.full['caps'][0]['six'])
    caps=cap_moments();dip=np.zeros(2);vadd=0.
    for group,w,(mass,m) in zip((slice(start,start+count),slice(start+count,None)),S.sides,caps,strict=True):
        # The first rim is flat before and after the cap pose.
        xyz[group,2]=xyz[group.start,2]
        c=np.cos(w.angle_end);s=np.sin(w.angle_end)
        dip+=np.array([[c,-s],[s,c]])@m;vadd+=mass
    tri=xyz[cloud.faces]
    vol=np.einsum('ij,ij->i',tri[:,0],np.cross(tri[:,1],tri[:,2]))/6
    if np.sum(vol)<=0:raise ArithmeticError('the oriented unlabeled closed mesh has nonpositive enclosed volume')
    vbase=float(np.sum(vol));b=np.sum(vol[:,None]*tri[:,:,:2].sum(axis=1),axis=0)/4
    shift=[]
    for t in phases:
        cs=np.cos(t);ss=np.sin(t);rot=np.array([[cs,ss],[-ss,cs]])
        shift.append(float(-2*dip@(rot@b-b)/(vbase+vadd)))
    J,A,B=parameters(S.modes);modes=[]
    for j,a,c1,b0,c2 in zip(J,A,S.port[1::2],B,S.port[2::2],strict=True):
        k=int(j);f=1-k*k
        ab=[(Fraction.from_float(float(d))+Fraction.from_float(float(u))/f,float(d+u/f))
             for d,u in ((a,c1),(b0,c2))]
        if any(x!=0 and val!=0 for x,val in ab):
            modes.append(dict(order=k,ideal_dyadic_support_amplitudes=[str(x) for x,val in ab],finite_support=[val for x,val in ab]))
    return dict(noncongruence_condition=dict(nonconstant_higher_waist_harmonic=bool(modes),nonzero_modes=modes,
          distinct_upper_and_lower_marker_planes=bool(xyz[start,2]!=xyz[start+count,2]),
          theorem='four uniquely marked circles and the open three-dimensional orbit of a nonround vertical cylindrical band',
          conditional_on_actual_embedded_C2_shell_and_other_piecewise_C21_charts=True),unmarked_oriented_polyhedral_volume=vbase,unmarked_polyhedral_horizontal_volume_moment=b.tolist(),
                exact_cap_integral_formula_evaluated_in_float=dip.tolist(),two_added_relief_volumes=vadd,
                phases=list(map(float,phases)),centered_volume_second_moment_change=shift,
                maximum_absolute_invariant_change=float(max(map(abs,shift))),true_quadrature_error_enclosed=False,
                positive_unlabelled_Hausdorff_distance_certified=False)
