"""Localized cubic/fifth first-preserving derivatives at one authenticated signed cap.

This module accepts one completed fixed-material entry from the signed run.
It reconstructs a single dense forward state from its stored coefficients.
No shape search, finite differencing of an adjoint, or angular quadrature is
used. It supplies floating diagnostics for a later interval calculation.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import qr

import r938_signed_first_preserving_fifth_on_three_returned_inverse_materials as signed


MODES = ((2,), (0,4), (2,6), (0,4), (2,))
SIZE = 15
WAIST_COLUMNS = (5,9,12)
FIRST = np.eye(SIZE)
# (Y,V,a,b,a20,a24,b24,a32,b32,a36,b36,a40,a44,b44,J5)
COMPONENTS = ((2,), (4,5), (7,9), (11,12))
SPHERE = signed.ports.lineage.fifth.Sphere


class Jet:
    """Two first directions and their mixed derivative; directions may be arrays."""
    __slots__ = ('v','a','b','ab')
    __array_priority__ = 1000

    def __init__(self,v,a=0.,b=0.,ab=0.):
        self.v,self.a,self.b,self.ab=v,a,b,ab

    def __add__(self,other):
        if isinstance(other,Jet):
            return Jet(self.v+other.v,self.a+other.a,self.b+other.b,self.ab+other.ab)
        return Jet(self.v+other,self.a,self.b,self.ab)

    __radd__=__add__

    def __neg__(self):
        return Jet(-self.v,-self.a,-self.b,-self.ab)

    def __sub__(self,other):
        return self+(-other)

    def __rsub__(self,other):
        return other+(-self)

    def __mul__(self,other):
        if isinstance(other,Jet):
            return Jet(self.v*other.v,self.a*other.v+self.v*other.a,
                       self.b*other.v+self.v*other.b,
                       self.ab*other.v+self.a*other.b+self.b*other.a+self.v*other.ab)
        return Jet(self.v*other,self.a*other,self.b*other,self.ab*other)

    __rmul__=__mul__

    def reciprocal(self):
        t=1./self.v
        return Jet(t,-self.a*t*t,-self.b*t*t,2*self.a*self.b*t**3-self.ab*t*t)

    def __truediv__(self,other):
        return self*(other.reciprocal() if isinstance(other,Jet) else 1./other)

    def __rtruediv__(self,other):
        return self.reciprocal()*other


def product_terms():
    rows=[]
    for j,frequencies in enumerate(MODES):
        order=[]
        for k in frequencies:
            terms=[]
            for i in range(j):
                h=j-1-i
                for x,n in enumerate(MODES[i]):
                    for y,m in enumerate(MODES[h]):
                        plus=int(n+m==k)
                        minus=int(abs(n-m)==k)
                        if plus or minus:
                            terms.append((i,x,h,y,(plus+minus)*.5,(minus-plus)*.5))
            order.append(terms)
        rows.append(order)
    return rows


TERMS=product_terms()


def forward_rhs(z,q,d):
    """Dimensionless core vector field, over reals or the local jet algebra."""
    Y,V,a,b,a20,a24,b24,a32,b32,a36,b36,a40,a44,b44,_=z
    aa=((a,),(a20,a24),(a32,a36),(a40,a44))
    bb=((b,),(0.,b24),(b32,b36),(0.,b44))
    S=(d+V*V)/d
    T=Y*V/(d+V*V)
    forcing=[(0.,)]
    for row in TERMS[1:]:
        coeff=[]
        for terms in row:
            value=0.
            for i,x,h,y,cc,ss in terms:
                value+=cc*aa[i][x]*(q*aa[h][y]-forcing[h][y])+ss*bb[i][x]*bb[h][y]
            coeff.append(S*value)
        forcing.append(coeff)
    (w20,w24),(w32,w36),(w40,w44),(w52,)=forcing[1:]
    return [V,q*Y,2*b,2*q*a,-T*w20,4*b24-T*w24,4*(q*a24-w24),
            2*b32-T*w32,2*(q*a32-w32),6*b36-T*w36,6*(q*a36-w36),
            -T*w40,4*b44-T*w44,4*(q*a44-w44),(4*a-2*T*b)*w52]


class PolarPolynomial:
    """Real Cartesian coefficients with the exact Fourier spin selected symbolically."""
    step=SPHERE.step

    def __init__(self,x):
        self.x=x
        self.q=[{}]
        self.h=[{(0,0):1.}]

    def coeff(self,terms,frequency,shift):
        return sum(c*self.x**((r+t)//2) for (r,t),c in terms.items()
                   if r-t+shift==frequency)

    def particular(self,j,k):
        hc=self.coeff(self.h[j],k,0)+self.coeff(self.h[j],-k,0)
        pos=self.coeff(self.q[j],k,2)
        neg=self.coeff(self.q[j],-k,2)
        h=4*self.x/(1+self.x)**2*hc
        return h-self.x*(pos+neg), k*(h-2*self.x*neg)

    def match(self,j,k,amplitude,particular):
        key=(k-2,0)
        self.q[j][key]=self.q[j].get(key,0.)+(particular-amplitude)/self.x**(k//2)


def outputs(z,x):
    """C24,C36,C44,I3,I5 with the polar angle held fixed on the transfer leaf."""
    sphere=PolarPolynomial(x)
    modes=((2,),(4,),(2,6),(4,),(2,))
    A={(1,2):z[2],(2,4):z[5],(3,2):z[7],(3,6):z[9],(4,4):z[12]}
    B={(2,4):z[6],(3,2):z[8],(3,6):z[10],(4,4):z[13]}
    R={}
    for j,g in enumerate(modes,1):
        sphere.step(j)
        for k in g:
            ap,p=sphere.particular(j,k)
            if j==5:
                p52=p
            else:
                if j>1:
                    R[j,k]=k*(A[j,k]+B[j,k])-p
                sphere.match(j,k,A[j,k],ap)
    return [R[2,4],R[3,6],R[4,4],-z[2]*R[3,2],z[-1]+z[2]*p52]


def jacobian(function,x):
    z=[Jet(float(v),a) for v,a in zip(x,FIRST)]
    out=function(z)
    return np.stack([np.broadcast_to(v.a if isinstance(v,Jet) else 0.,(SIZE,)) for v in out])


def mixed(function,x,a,b):
    out=function([Jet(float(v),float(da),float(db)) for v,da,db in zip(x,a,b)])
    return np.array([v.ab if isinstance(v,Jet) else 0. for v in out])


def bracket_weight(x,q,d):
    """The local signed-potential response vector; all derivatives are algebraic."""
    def X0(z):
        return forward_rhs(z,0.,d)

    def X1(z):
        return [b-a for a,b in zip(X0(z),forward_rhs(z,1.,d))]

    v0=np.asarray(X0(x));v1=np.asarray(X1(x))
    D0=jacobian(X0,x);D1=jacobian(X1,x)
    bracket=D1@v0-D0@v1
    def second(v,D):
        return (mixed(X1,x,v,v0)+D1@(D0@v)-mixed(X0,x,v,v1)
                -D0@(D1@v)-D@bracket)
    w=-x[3]/x[2]
    wp=2*(w*w-q)
    return (second(v0,D0)+q*second(v1,D1))*.25+w*bracket+wp*v1


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fixed_case(summary_path,checkpoint_path,expected_summary_sha,name):
    raw=Path(summary_path).read_bytes()
    if sha(raw)!=expected_summary_sha:
        raise ValueError('signed summary differs from the requested receipt')
    doc=json.loads(raw)
    if doc['input_summary']!=signed.RECEIPT or doc['source_rows']!=signed.ARCHIVE:
        raise ValueError('the two archived inverse input identities differ')
    entries=[b for b in doc['branches'] if b['name']==name]
    if len(entries)!=1 or entries[0].get('status')!='complete':
        raise ValueError('one completed fixed-material branch is required')
    b=entries[0];path=Path(checkpoint_path)
    if path.name!=b['checkpoint']['name'] or sha(path.read_bytes())!=b['checkpoint']['sha256']:
        raise ValueError('incorrect frozen signed checkpoint')
    with np.load(path,allow_pickle=False) as a:
        for key,value in (('parameters',b['parameters']),('controls',b['fixed_controls']),('supports',signed.SUPPORTS)):
            if not np.array_equal(a[key],np.asarray(value)):
                raise ValueError('frozen checkpoint differs in '+key)
    return b


def frozen_shoulder_response(entry,rtol=4e-12,fractions=None):
    """Return the exact-data identities and a floating five-point rank diagnostic.

    A successful entry from fixed_case is required. A second call at finer rtol
    and then interval bounds are needed before interpreting a numerical rank as
    a rigorous theorem. Fractions are inside the first nonconstant shoulder.
    """
    if entry.get('status')!='complete' or not entry.get('actual_fixed_upper'):
        raise ValueError('missing completed signed physical endpoint')
    if fractions is None:
        fractions=np.arange(1,32)/32
    fractions=np.asarray(fractions,dtype=float)
    if (fractions.ndim!=1 or fractions.size<5 or not np.isfinite(fractions).all()
            or np.unique(fractions).size!=fractions.size or np.any((fractions<=0)|(fractions>=1))):
        raise ValueError('all shoulder nodes must be finite, distinct and interior; at least five are required')
    low=entry['final_independent'];high=entry['actual_fixed_upper']
    material=signed.Material(entry['parameters'])
    scalar=material.scalar(np.array(entry['fixed_controls']))
    d=float(low['D0'])
    if min(d,abs(low['H4']),abs(low['H6']))<=1e-12:
        raise ValueError('lost the physical scale or the three correction columns')
    c=[low['waist4'],high['waist']['3']['6'],high['waist']['4']['4']]
    initial=np.zeros(SIZE+2)
    initial[0]=initial[2]=initial[-1]=1.
    initial[list(WAIST_COLUMNS)]=c
    # Last two entries separately carry U,U'. They never enter the shape adjoint.
    y=initial.copy();pieces=[];s=0.
    for kind,coefficient in scalar.blocks:
        if kind is not None:
            raise ValueError('expected a signed inverse polynomial piece')
        width=coefficient(.5)[0]
        if width<=0:
            raise ValueError('nonpositive canonical piece')
        def rhs(u,z,coefficient=coefficient):
            speed,q=coefficient(u)
            return speed*np.r_[forward_rhs(z[:SIZE],q,d),z[-1],q*z[-2]]
        result=solve_ivp(rhs,(0.,1.),y,method='DOP853',rtol=rtol,atol=.003*rtol,
                         max_step=.1,dense_output=True)
        if not result.success:
            raise ValueError(result.message)
        pieces.append(dict(start=s,end=s+width,width=width,coef=coefficient,state=result.sol))
        y=result.y[:,-1];s+=width
    Y,V,a,b=y[:4]
    x=(Y-V)/(Y+V)
    if not (Y>0 and x>0 and a>0):
        raise ValueError('invalid recovered sphere or first trace')
    actual=np.array(outputs(y[:SIZE],x))
    terminal=high['true_fifth']['terminal']
    full_fields={}
    for j,modes in enumerate(((2,),(0,4),(2,6),(0,4)),1):
        for k,idx in zip(modes,COMPONENTS[j-1]):
            full_fields['a'+str(j)+'_'+str(k)]=(y[idx],terminal[str(j)][str(k)][0])
            if k:
                full_fields['b'+str(j)+'_'+str(k)]=(y[idx+1],terminal[str(j)][str(k)][1])
    full_fields.update(d=(Y*Y-V*V,d),H2=(2*(a+b),low['H2']),
                       Aend=(a,low['A2']),I3=(actual[3],low['I3']),
                       I5=(actual[4],high['I5']),J5=(y[SIZE-1],high['true_fifth']['Wronskian_annulus']))
    scale=lambda v,w: max(1.,abs(v),abs(w))
    errors={k:float(abs(v-w)/scale(v,w)) for k,(v,w) in full_fields.items()}
    # Near a true zero, compare cancellations on the scale of their constituent
    # physical terms as well as reporting their absolute error.
    errors['I3']=float(abs(actual[3]-low['I3'])/(1+abs(low['I3_annulus'])+abs(low['I3_disk'])))
    errors['I5']=float(abs(actual[4]-high['I5'])/(1+abs(y[SIZE-1])+abs(high['I5']-y[SIZE-1])))
    errors['H2']=float(abs(2*(a+b)-low['H2'])/(1+2*abs(a)+2*abs(b)))
    re=abs(actual[:3])/(1+np.array([4*(abs(y[5])+abs(y[6])),6*(abs(y[9])+abs(y[10])),
                                    4*(abs(y[12])+abs(y[13]))]))
    audit=dict(physical_output=actual.tolist(),archived_I3_I5=[low['I3'],high['I5']],
               signed_field_relative_errors=errors,three_elimination_relative_residuals=re.tolist(),
               first_Robin=2*(a+b),recovered_x=x,actual_H4_H6_H8_H10=[low['H'+str(k)] for k in (4,6,8,10)])
    if max(max(errors.values()),float(np.max(re)))>5e-6:
        return dict(status='forward recovery failed',audit=audit)
    adj=jacobian(lambda z:outputs(z,x),y[:SIZE])
    for piece in reversed(pieces):
        def reverse(u,lam,piece=piece):
            state=piece['state'](u)[:SIZE]
            speed,q=piece['coef'](u)
            D=jacobian(lambda z:forward_rhs(z,q,d),state)
            return (-speed*lam.reshape(5,SIZE)@D).ravel()
        result=solve_ivp(reverse,(1.,0.),adj.ravel(),method='DOP853',rtol=rtol,
                         atol=.003*rtol,max_step=.1,dense_output=True)
        if not result.success:
            raise ValueError(result.message)
        piece['adjoint']=result.sol
        adj=result.y[:,-1].reshape(5,SIZE)
    Cc=adj[:3,WAIST_COLUMNS]
    Ic=adj[3:,WAIST_COLUMNS]
    diag=np.array([low['H4'],low['H6'],low['H4']])
    expected=np.tril(Cc,-1)+np.diag(diag)
    error=np.max(abs(Cc-expected)/(1+abs(expected)))
    audit.update(waist_constraint_matrix=Cc.tolist(),waist_output_matrix=Ic.tolist(),
                 correction_diagonal_and_upper_error=float(error))
    if error>5e-6:
        return dict(status='adjoint recovery failed',audit=audit)
    eliminate=np.linalg.solve(Cc.T,Ic.T).T
    audit['elimination_weights']=eliminate.tolist()
    ends=np.array([p['end'] for p in pieces])
    sites=material.ends[1]+material.widths[1]*fractions
    columns=[];weak=[]
    for s in sites:
        i=min(np.searchsorted(ends,s),len(pieces)-1);piece=pieces[i]
        u=(s-piece['start'])/piece['width']
        v=piece['state'](u);L=piece['adjoint'](u).reshape(5,SIZE)
        row=L[3:]-eliminate@L[:3]
        q=piece['coef'](u)[1]
        z=v[:SIZE];Y,V,a,b=z[:4];U,Up=v[-2:]
        w=-b/a;wp=2*(w*w-q)
        def weight(f,fp,g,gp):
            return .5*fp*gp+(.5*q+wp)*f*g+w*(fp*g+f*gp)
        physical=(weight(Y,V,Y,V),weight(Y,V,U,Up),weight(U,Up,U,Up))
        columns.append(np.r_[physical,row@bracket_weight(z,q,d)])
        # A local weak potential value, before L*=d²/4+d(w·), so that the
        # pointwise weight has an independent bump-integral implementation.
        base=np.array(forward_rhs(z,0.,d));unit=np.array(forward_rhs(z,1.,d))
        weak.append((row@(unit-base)).tolist())
    matrix=np.array(columns).T
    norms=np.linalg.norm(matrix,axis=1)
    if np.any(~np.isfinite(norms)) or min(norms)==0.:
        return dict(status='zero or nonfinite sampled weight row',audit=audit,
                    canonical_sites=sites.tolist(),five_weight_rows=matrix.tolist())
    scaled=matrix/norms[:,None]
    pivots=qr(scaled,pivoting=True,mode='economic')[2][:5]
    chosen=scaled[:,pivots]
    singular=np.linalg.svd(scaled,compute_uv=False)
    # These five actual test functions fit inside the first varying shoulder.
    # All evaluations below reuse the same saved dense states and adjoints.
    centers=sites[pivots]
    lo=material.ends[1];hi=material.ends[2]
    radii=np.array([.18*min(s-lo,hi-s,min(abs(s-t) for j,t in enumerate(centers) if j!=i))
                    for i,s in enumerate(centers)])
    if not np.isfinite(radii).all() or np.any(radii<=0.):
        raise ValueError('the chosen shoulder nodes have no positive finite bump halfwidth')
    def bump_matrix(order):
        nodes,weights=np.polynomial.legendre.leggauss(order)
        cols=[]
        for center,radius in zip(centers,radii):
            intervals=np.r_[center-radius,ends[(ends>center-radius)&(ends<center+radius)],center+radius]
            total=np.zeros(5)
            for left,right in zip(intervals[:-1],intervals[1:]):
                width=right-left
                for node,wt in zip(nodes,weights):
                    s=.5*(right+left+width*node)
                    piece=pieces[min(np.searchsorted(ends,s),len(pieces)-1)]
                    u=(s-piece['start'])/piece['width'];v=piece['state'](u);z=v[:SIZE]
                    L=piece['adjoint'](u).reshape(5,SIZE);dual=L[3:]-eliminate@L[:3]
                    qcoef=np.array(forward_rhs(z,1.,d))-np.array(forward_rhs(z,0.,d))
                    Y,_,a,b=z[:4];U=v[-2];t=(s-center)/radius
                    dp=-6*t*(1-t*t)**2/radius
                    ddp=(-6+36*t*t-30*t**4)/radius**2
                    lf=(ddp*.25+(b/a)*dp)*35/(32*radius)
                    total+=.5*width*wt*lf*np.r_[Y*Y,Y*U,U*U,dual@qcoef]
            cols.append(total)
        return np.stack(cols,axis=1)
    moment12=bump_matrix(12);moment24=bump_matrix(24)
    normalized_bump=moment24/norms[:,None]
    return dict(status='floating localized response',name=entry['name'],rtol=rtol,
        input_checkpoint=entry['checkpoint'],new_material_trajectories=0,reconstructed_dense_forward=1,
        vector_backward_sweeps=1,actual_prescribed_initial_waist_coefficients=c,
        audit=audit,shoulder_fractions=fractions.tolist(),canonical_sites=sites.tolist(),
        five_weight_rows=matrix.tolist(),weak_potential_weights_at_sample=np.array(weak).T.tolist(),
        row_norms=norms.tolist(),row_normalized_singular_values=singular.tolist(),
        selected_indices=pivots.tolist(),selected_fractions=fractions[pivots].tolist(),
        compact_bump_centers=centers.tolist(),compact_bump_halfwidths=radii.tolist(),
        compact_bump_weak_matrix=moment24.tolist(),
        normalized_bump_quadrature_change=float(np.max(abs(moment24-moment12)/norms[:,None])),
        row_normalized_bump_determinant=float(np.linalg.det(normalized_bump)),
        row_normalized_bump_singular_values=np.linalg.svd(normalized_bump,compute_uv=False).tolist(),
        selected_row_normalized_determinant=float(np.linalg.det(chosen)),
        selected_row_normalized_singular_values=np.linalg.svd(chosen,compute_uv=False).tolist())


def analyze_saved(summary_path,checkpoint_path,expected_summary_sha,name,rtol=4e-12,fractions=None):
    """Pure public interface for one requested branch of a real signed receipt."""
    entry=fixed_case(summary_path,checkpoint_path,expected_summary_sha,name)
    result=frozen_shoulder_response(entry,rtol,fractions)
    result.update(signed_summary_sha256=expected_summary_sha,case_name=name,
                  checkpoint_sha256=entry['checkpoint']['sha256'],
                  source_sha256=sha(Path(__file__).read_bytes()))
    return result
