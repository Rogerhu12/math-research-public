"""Joint physical metric/contact/depth directions and a chord-preserving actual area step."""
import numpy as np
from scipy.optimize import linprog
from r938_simultaneous_upper_and_lower_gram_supports_for_four_cubic_cartesian_controls import weights
from r938_actual_terminal_affine_motion_and_spherical_support_cuts_on_the_cubic_helix import terminal_table_maps

def ramp(n,arcs):
    r=np.clip((np.arange(n)-(n-1-3*arcs))/(3*arcs),0.,1.)
    return r*r*(3.-2.*r)

def area_and_gradient(rule,controls):
    T=(rule.end+rule.B@controls)[:,1:3]
    cross=np.cross(T[:,0],T[:,1]);length=np.linalg.norm(cross,axis=1)
    if np.any(length==0):raise ArithmeticError('singular area cubature')
    n=cross/length[:,None]
    A=np.sum(rule.w*length)
    cov=np.stack((np.cross(T[:,1],n),np.cross(n,T[:,0])),axis=1)
    J=np.einsum('n,nik,nij->kj',rule.w,rule.B[:,1:3],cov,optimize=True)
    return A,J,n,rule.w*length

def choose_direction(q,gram,physical,peaks,facets,rules,limit,arcs,depth_weight,area_weight):
    k=q.shape[1];dim=3*k;blend=ramp(len(q),arcs);a=[];rhs=[]
    def row(J):
        return np.r_[J.ravel(),np.zeros(6)]
    def bound(group,value,J):
        v=row(J/peaks[group]);v[dim+group]=-1.;a.append(v);rhs.append(-value/peaks[group])
    for value,e,sign,J,origin in gram:
        bound(0 if sign==1 else 3,value-np.sum(J*origin),np.einsum('h,hij->ij',blend[3*e:3*e+4],J))
    for group,value,e,z,J in physical:
        if group in (1,2):bound(group,value,float(weights(z)@blend[3*e:3*e+4])*J)
    report,lines=facets.read(q[-1])
    for value,J in lines:
        v=row(-J);v[dim+4]=1.;a.append(v);rhs.append(value)
    for rule in rules:
        A,J,_,_=area_and_gradient(rule,q[-1]);relative=A/rule.area-1.
        for sign in (-1,1):
            v=row(sign*J/rule.area);v[dim+5]=-1.;a.append(v);rhs.append(-sign*relative)
    cost=np.r_[np.zeros(dim),1.,.42,.52,.38,-depth_weight,area_weight]
    fit=linprog(cost,A_ub=a,b_ub=rhs,bounds=[(-limit,limit)]*dim+[(0.,1.06)]*4+
                [(-.2,.18) if lines else (0.,0.),(0.,1.)],method='highs')
    info=dict(status=int(fit.status),message=fit.message,actual_facet_rows=len(lines),area_rows=2*len(rules),
              starting_depth=report['terminal_depth_lower'],all_cartesian_columns=dim,arcs=arcs)
    if not fit.success:return None,info
    info.update(predicted_depth=float(fit.x[-2]),maximum_relative_area_defect=float(fit.x[-1]))
    return blend[:,None,None]*fit.x[:dim].reshape(k,3),info

class ChordArea:
    def __init__(self,shell,rules):
        self.shell=shell;self.rules=rules
        self.indices={tuple(v):i for i,v in enumerate(shell.mesh.labels)}

    def correction(self,q,pair,which,arcs):
        ids=[self.indices[tuple(x)] for x in pair]
        X=self.shell.end[ids,0]+self.shell.B[ids,0]@q[-1]
        chord=X[1]-X[0];length=np.linalg.norm(chord)
        if length<=1.e-12:raise ArithmeticError('zero marked chord')
        e=chord/length;A,_,n,mass=area_and_gradient(self.rules[which],q[-1])
        target=self.rules[which].area;b=np.clip((n@e)**2,0.,1.)
        def value(lam):
            return float(mass@(lam*np.sqrt((1.-b)+lam*lam*b)))
        ratio=target/A
        lo=min(ratio,np.sqrt(ratio))*.999999999999
        hi=max(ratio,np.sqrt(ratio))*1.000000000001
        if value(lo)>target or value(hi)<target:raise ArithmeticError('area root bracket did not enclose')
        for _ in range(52):
            mid=(lo+hi)/2
            if value(mid)>target:hi=mid
            else:lo=mid
        lam=(lo+hi)/2;K=(lam-1.)*(np.eye(3)-np.outer(e,e))
        maps=terminal_table_maps(q,arcs)
        extra=np.einsum('...k,k->...',maps,K.ravel())
        # Row six is the constant scalar basis. Shift the affine map to the
        # actual first mark, so each endpoint of the chosen chord is fixed.
        extra[:,6]-=ramp(len(q),arcs)[:,None]*(X[0]@K)
        y=self.shell.end[ids,0]+self.shell.B[ids,0]@(q[-1]+extra[-1])
        return extra,dict(rule=int(which),target=float(target),input_area=float(A),
                          corrected_cubature=value(lam),axis=e.tolist(),anchor=X[0].tolist(),
                          lambda_value=lam,labels=pair,finite_mark_roundoff=float(abs(y-X).max()),
                          enclosure=False)

    def differential(self,q,d,pair,which,arcs):
        eps=2.**-18/max(1.,float(np.max(abs(d))))
        up,_=self.correction(q+eps*d,pair,which,arcs)
        down,_=self.correction(q-eps*d,pair,which,arcs)
        return d+(up-down)/(2*eps)
