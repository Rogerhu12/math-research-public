"""Reconstruct a common-material cubic endpoint along the attained two-clock helical trajectory."""
from fractions import Fraction
from math import comb
import numpy as np
from numpy.polynomial.polynomial import polyadd,polymul,polysub
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames,columns
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter
from r938_shared_rational_junction_positions_and_the_two_actual_control_time_extrema import weights,Joined
from r938_attained_rational_time_witnesses_and_the_spatial_derivatives_of_both_gram_extrema import exact
from r938_exact_gram_curvature_and_ordered_ball_time_polynomials_after_material_clock_registration import polynomial_power,vdot,bcoeff
from r938_two_sided_whole_time_gram_extrema_of_a_marked_rational_helical_history import extrema


def common_material(proper,cubic):
    same=('initial_field','physical_clock','nodes','phase_seed','angle_phases','registered_pose',
          'nonlinear_endpoint_parent','original_centers','original_radius',
          'received_adjacent_centers','received_adjacent_radius','received_affine_centers','received_affine_radius',
          'received_final_centers','received_final_radius','radius','original_sha256','received_change_sha256',
          'received_affine_sha256','received_final_sha256')
    if any(proper[k]!=cubic[k] for k in same):
        raise ValueError('different frozen initial material, angular phase, endpoint, clock or shared cubic ancestors')
    for key in ('original_controls','received_changes','received_affine','received_final_layer'):
        a=np.asarray(cubic[key])
        if not np.array_equal(a,np.asarray(proper[key])) or np.any(a[0]):
            raise ValueError('two spatial histories have different original cubic controls')
    if np.any(np.asarray(cubic['received_outer_layer'])[0]) or np.any(np.asarray(cubic['new_controls'])[0]):
        raise ValueError('a later cubic spatial field moves the physical initial surface')


class CubicTable:
    """The first fourteen changes are the actual common Cartesian array. Append the two later cubic layers."""
    def __init__(self,x,y,B,old,local8,q8,local3,q3,fresh):
        self.x=x;self.y=y;self.layers=[(B,old)]
        end=y+B@old[-1]
        for functions,q in ((local8,q8),(local3,q3)):
            a=np.concatenate((x,end-x,functions),axis=2)
            if a.shape[2]!=q.shape[1] or len(q)!=len(old):
                raise ValueError('incorrect spatial order in one of the two true cubic layers')
            self.layers.append((a,q));end=end+a@q[-1]
        self.basis=np.concatenate((end,fresh),axis=2)

    def controls(self,t0,t1,e):
        i=3*e
        C=np.stack([(1.-t)*self.x+t*self.y for t in np.linspace(t0,t1,4)])
        for b,q in self.layers:C+=b[None]@q[i:i+4,None]
        return C


def cubic_weights(h):
    return np.array([(1.-h)**3,3*h*(1.-h)**2,3*h*h*(1.-h),h**3])


def mix_power(left,right):
    a,b=exact([left,right])
    return np.array([a,0,0,10*(b-a),-15*(b-a),6*(b-a)],dtype=object)


def scalar_mix(left,right,h):
    if h==0.:return left
    if h==1.:return right
    return left+(right-left)*h**3*(10.+h*(-15.+6*h))


def power_cubic(q):
    return np.array([q[0],3*(q[1]-q[0]),3*(q[2]-2*q[1]+q[0]),q[3]-3*q[2]+3*q[1]-q[0]],dtype=object)


class CubicMaterial:
    def __init__(self,raw,record,sites,radius):
        self.mesh=raw.mesh;sh=raw.parent.shell;self.nodes=sh.nodes
        f8=frames(record['received_outer_centers']);r8=record['received_outer_radius']
        f3=frames(record['new_centers']);r3=record['new_radius'];fresh=frames(sites)
        q8=np.asarray(record['received_outer_layer']);q3=np.asarray(record['new_controls'])
        if np.any(sh.original[:,-6:]) or np.any(sh.original[:,sh.old_n:-6]):
            raise ValueError('the restored common fourteen-control baseline has an extra active block')
        # Its unused last rational columns are zero and may be omitted. All existing
        # short tables have separately evaluated GL4 and GL8 versions of these same scalar fields.
        old=sh.original[:,:sh.old_n]
        def local(M):return [columns(M,f,r) for f,r in ((f8,r8),(f3,r3),(fresh,radius))]
        def build(x,y,b,s):
            return CubicTable(x,y,b[:,:,:sh.old_n],old,s[0],q8,s[1],q3,s[2])
        self.table=build(self.mesh.f,self.mesh.rotated,self.mesh.b,local(self.mesh.material))
        self.parts=[]
        for tab in self.mesh.short.tables:
            base=tab.base
            small=[base.reduce(columns(base.raw,f,r)) for f,r in ((f8,r8),(f3,r3),(fresh,radius))]
            self.parts.append(build(tab.start,tab.end,tab.B,small))
        self.full=self.table.basis;self.short=[part.basis for part in self.parts]

    def edge(self,e):
        t0,t1=map(parameter,self.nodes[e:e+2])
        return self.table.controls(t0,t1,e),[p.controls(t0,t1,e) for p in self.parts]


class Graft:
    """At each label blend complete positions, then move shared nodes, the terminal frame and adjacent arcs."""
    jacobian=staticmethod(Joined.jacobian)
    def __init__(self,received,cubic,edge_coefficients):
        self.received=received;self.mesh=received.mesh;self.parent=received.parent;self.edge=received.edge
        self.basis=cubic;self.C,self.Cshort=cubic.edge(self.edge)
        self.coefficients=edge_coefficients;self.q=None;self.index=received.index
        self.delta=None

    def fields(self,h):
        if self.delta is None or self.delta[0]!=h:
            old,near=self.received.evaluate(h,None,None);w=cubic_weights(h)
            y=np.tensordot(w,self.C,axes=1)
            moments=[np.tensordot(w,C,axes=1) for C in self.Cshort]
            self.delta=(h,old,near,y,moments,y-old,[b-a for a,b in zip(near,moments,strict=True)])
        return self.delta[1:]

    def evaluate(self,h,unused_clock,unused_cart):
        old,near,other,moments,dy,dnear=self.fields(h)
        beta=scalar_mix(*self.coefficients,h)
        q=np.tensordot(weights(h),self.q[2*self.edge:2*self.edge+3],axes=1)
        def val(x,y,v,B):
            if beta==0.:mixed=x
            elif beta==1.:mixed=y
            else:mixed=x+beta*v
            return mixed+B@q
        return val(old,other,dy,self.basis.full),[val(x,y,v,B) for x,y,v,B in zip(near,moments,dnear,self.basis.short,strict=True)]

    def combined_columns(self,basis,displacement):
        J,empty=self.jacobian(basis)
        return np.concatenate((J,displacement[...,None,:]),axis=-2),empty

    def grid_columns(self,ids,h,clock,cart):
        return self.combined_columns(self.basis.full[ids],self.fields(h)[4][ids])

    def short_columns(self,index,h,clock,cart):
        return self.combined_columns(self.basis.short[-1][index],self.fields(h)[5][-1][index])

    def marked(self,label,tolerance,splits):
        key=tuple(label);old=self.received;i=self.index[key]
        if key not in old.marked_cache:
            old.marked_cache[key]=old.old_marked.data(key,old.clock,old.cart)
        (_,G,A,_),g=old.marked_cache[key]
        base=polynomial_power(G,3);D=np.array([1,0,2,0,1],dtype=object)
        ww=polymul(base,D)
        p=[np.array(x,dtype=object) for x in ((1,0,0,0,-1),(0,0,8,0,-8),(0,0,2,0,2))]
        native=exact(old.basis.full[i,1:3]);current=exact(self.basis.full[i,1:3])
        oldq=np.stack([native@a for a in exact(old.q[2*self.edge:2*self.edge+3])])
        newq=np.stack([current@a for a in exact(self.q[2*self.edge:2*self.edge+3])])
        cubic=power_cubic(exact(self.C[:,i,1:3]))
        beta=mix_power(*self.coefficients);one_minus=polysub([Fraction(1)],beta)
        T=[[],[]]
        for row in range(2):
            for k in range(3):
                u=sum((py*oldq[j,row,k] for j,py in enumerate(p)),np.full(5,Fraction(0),dtype=object))
                v=sum((py*newq[j,row,k] for j,py in enumerate(p)),np.full(5,Fraction(0),dtype=object))
                retained=polyadd(polymul(A[row][k],D),polymul(base,u))
                blended=polyadd(polymul(one_minus,retained),polymul(ww,polymul(beta,cubic[:,row,k])))
                T[row].append(polyadd(blended,polymul(base,v)))
        polys=[vdot(T[a],T[b]) for a,b in ((0,0),(0,1),(1,1))]+[polymul(ww,ww)]
        degree=max(map(len,polys))-1
        table=np.stack([bcoeff(poly,degree) for poly in polys],axis=1)
        if min(table[:,3])<=0:raise ArithmeticError('nonpositive marked denominator')
        a,b,d=g[0,0],g[0,1],g[1,1]
        return extrema(table,(a,b,d,a*d-b*b),tolerance,splits)


def full_direction(rows,slots,table,peaks,trust,objective,blend,free_beta):
    # Every endpoint correction belongs to its single global node even when the row
    # came from the adjacent edge. Only shape controls supported on moved edges enter.
    from scipy.sparse import coo_matrix,hstack
    from scipy.optimize import linprog
    width=table.shape[1]*3;lookup={v:i for i,v in enumerate(slots)}
    nr=len(rows);spatial=width*len(slots);dim=spatial+len(free_beta)
    beta_slots={k:spatial+i for i,k in enumerate(free_beta)}
    ii=[];jj=[];vv=[];rhs=[];kinds=[];scale=np.ones(dim)
    for n,(kind,value,e,local,h) in enumerate(rows):
        kinds.append(kind);rhs.append(-value/peaks[kind])
        coeff=local/peaks[kind]
        for node,w in zip((2*e,2*e+1,2*e+2),weights(h),strict=True):
            if node not in lookup or not w:continue
            nonzero=np.flatnonzero(coeff[:width]);ids=lookup[node]*width+nonzero
            vals=w*coeff[nonzero]
            ii.extend([n]*len(vals));jj.extend(ids);vv.extend(vals)
            scale[ids]=np.maximum(scale[ids],abs(vals))
        t=scalar_mix(0.,1.,h)
        for node,w in ((e,1.-t),(e+1,t)):
            if node in beta_slots and w and coeff[-1]:
                idx=beta_slots[node];v=w*coeff[-1];ii.append(n);jj.append(idx);vv.append(v);scale[idx]=max(scale[idx],abs(v))
    J=coo_matrix((vv,(ii,jj)),shape=(nr,dim)).tocsr().multiply(1./scale)
    epi=coo_matrix((-np.ones(nr),(np.arange(nr),kinds)),shape=(nr,len(objective)))
    c=np.r_[np.full(2*dim,3.e-4),np.asarray(objective)]
    positive=np.full(dim,trust);negative=positive.copy()
    for node,idx in beta_slots.items():
        positive[idx]=min(trust,(1.-blend[node])*scale[idx]);negative[idx]=min(trust,blend[node]*scale[idx])
    opt=linprog(c,A_ub=hstack([J,-J,epi],format='csr'),b_ub=rhs,
                bounds=[(0.,v) for v in np.r_[positive,negative]]+[(0,None)]*len(objective),method='highs')
    rec=dict(status=int(opt.status),message=opt.message,rows=nr,shared_real_scalar_variables=dim)
    if not opt.success:return None,None,rec
    dz=np.zeros_like(table)
    movement=(opt.x[:dim]-opt.x[dim:2*dim])/scale
    dz[slots]=movement[:spatial].reshape((-1,*table.shape[1:]))
    db=np.zeros(len(blend));db[free_beta]=movement[spatial:]
    return dz,db,dict(rec,predicted=(peaks*opt.x[-len(objective):]).tolist())
