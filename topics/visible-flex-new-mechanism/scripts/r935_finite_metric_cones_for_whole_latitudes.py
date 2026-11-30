"""Finite latitude rotations/translations and phase shifts with full-metric two-sided cone tests."""
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import BSpline
from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_finite_latitude_poses_on_the_broad_shoulder import axis_table,PIVOT
from r935_whole_core_sparse_cartesian_spline_differential import Basis
from r935_actual_broad_shoulder_and_shared_closed_material import B


class SupportedBasis(Basis):
    def __init__(self,breaks,count,outer_flat):
        super().__init__(breaks,count)
        if outer_flat:
            # Unrestricted cubic control index j+3 vanishes after knot t[j+7].
            end=self.radial.t[np.arange(self.radial_count)+7]
            keep=end<=B
            if not keep.any():raise ValueError('empty supported control space')
            self.radial=BSpline(self.radial.t,self.radial.c[:,keep],3,extrapolate=False)
            self.radial_count=int(sum(keep));self.size=self.radial_count*self.count
        self.name=[self.breaks.tolist(),self.count,bool(outer_flat)]


class FinitePose:
    def __init__(self,parent,basis,axis,coeff):
        self.parent=parent;self.book=parent.book;self.base=parent.base;self.basis=basis;self.axis=axis
        self.coeff=np.asarray(coeff,float)
        if axis not in (-1,0,1,2) or self.coeff.shape!=(basis.radial_count,4 if axis<0 else 3):
            raise ValueError('invalid finite shift, pose or spatial coefficient')
        if not np.isfinite(self.coeff).all():raise ValueError('nonfinite rate coefficient')
        self._tag=['finite commutative pose and material longitude shift',parent.tag(),basis.name,axis,aid(self.coeff)]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):
        r=self.parent.added_displacement()
        return 6.+3.*r+float(np.linalg.norm(self.coeff,axis=1).max())
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));x=y.ravel()
        def read():
            c,cy,cyy=(self.basis.radial(x,nu=j)@self.coeff for j in (0,1,2))
            src=self.parent.orbit(x,p.ravel()+beta+c[:,-1],0.)['six']
            X,t,Y,tt,tq,qq=src.swapaxes(0,1)
            sy=cy[:,-1,None];syy=cyy[:,-1,None]
            xx=tt+2*sy*tq+sy**2*qq+syy*Y
            xy=tq+sy*qq;t=t+sy*Y
            if self.axis<0:
                six=np.stack((X+c[:,:3],t+cy[:,:3],Y,xx+cyy[:,:3],xy,qq),axis=1)
            else:
                k=np.eye(3)[self.axis];R,Ry,Ryy=axis_table(k,c[:,0],cy[:,0],cyy[:,0])
                mul=lambda a,v:(a@v[:,:,None])[:,:,0]
                z=X-PIVOT
                six=np.stack((PIVOT+mul(R,z)+c[:,1,None]*k,mul(R,t)+mul(Ry,z)+cy[:,1,None]*k,
                    mul(R,Y),mul(R,xx)+2*mul(Ry,t)+mul(Ryy,z)+cyy[:,1,None]*k,
                    mul(R,xy)+mul(Ry,Y),mul(R,qq)),axis=1)
            if not np.isfinite(six).all():raise ArithmeticError('nonfinite realized latitude two-jet')
            return dict(six=rotate(six,beta).reshape(*y.shape,6,3))
        return self.book.unit('actual shifted latitude with two spatial traces',
                              [self.tag(),aid(y),aid(p),float(beta)],read)


def dataset(S,grids,basis,axis):
    T=[];speed=[];u=[];J=[];old=[]
    for g in grids:
        X,t,p=S.orbit(g.y,g.p,0.)['six'][:,:3].swapaxes(0,1)
        m=g.L[:,0,0];D=g.L[:,1,1];l=np.linalg.norm(p,axis=1)
        if np.min(l)<=0 or max(abs(g.L[:,1,0]))>1e-12:raise ValueError('need positive true latitude and same orthogonal target')
        if axis<0:
            V=np.concatenate((np.broadcast_to(np.eye(3),(len(l),3,3)),p[:,None,:]),axis=1)
        else:
            k=np.eye(3)[axis]
            V=np.stack((np.cross(k,X-PIVOT),np.broadcast_to(k,X.shape),p),axis=1)
        a=basis.radial(g.y,nu=1)/m[:,None]
        J.append((a[:,None,:,None]*V.transpose(0,2,1)[:,:,None,:]).reshape(len(l),3,-1))
        T.append(p/l[:,None]);u.append(t/m[:,None]);speed.append(l/D);old.append(g.B@g.B.swapaxes(1,2))
    return [np.concatenate(v) for v in (T,speed,u,J,old)]


def search(S,grids,basis,axis,opt):
    T,s,u,J,original=dataset(S,grids,basis,axis)
    ss=s*s;N=u-T*np.einsum('ij,ij->i',u,T)[:,None];a=np.linalg.norm(N,axis=1)
    if a.min()<1e-10:raise ArithmeticError('zero transverse speed')
    n=N/a[:,None];width=basis.radial_count;dim=J.shape[-1]
    bounds=np.tile(opt['free_bounds'] if axis<0 else opt['axis_bounds'],width)
    lo=max(float(np.max(abs(ss-1.)))+2e-8,1e-6)
    hi=float(np.max(abs(np.linalg.eigvalsh(original)-1.)))
    initial=hi;zero=np.zeros(dim);best=None;records=[]
    for step in range(opt['bisections']):
        eta=min(.999999,(hi+lo)/2)
        if eta<=lo:break
        fu=1+eta;fl=1-eta
        if not np.all((fl<ss)&(ss<fu)):
            records.append(dict(eta=eta,issue='true circumference crosses the proposed Gram window'));break
        hu=np.sqrt(fu/(fu-ss));hl=np.sqrt(fl/(ss-fl))
        val=zero.copy();AA=[];bb=[];smallest=None
        for it in range(opt['separations']+1):
            U=u+np.einsum('nik,k->ni',J,val);xi=np.einsum('ni,ni->n',T,U)
            up=U+((hu-1)*xi)[:,None]*T
            lu=np.linalg.norm(up,axis=1);ll=np.sqrt(fl+(hl*xi)**2)
            upper=lu-np.sqrt(fu);lower=ll-np.einsum('ni,ni->n',n,U)
            residual=float(max(upper.max(),lower.max()))
            if residual<=opt['cone_error']:break
            if it==opt['separations']:break
            good_upper=np.flatnonzero(upper>opt['cone_error'])
            good_lower=np.flatnonzero(lower>opt['cone_error'])
            for sign,ix,err in ((1,good_upper,upper),(-1,good_lower,lower)):
                if not ix.size:continue
                ix=ix[np.argsort(err[ix])[-opt['cuts_per_sign']:]]
                if sign>0:
                    v=up[ix]/lu[ix,None]
                    v+=((hu[ix]-1)*np.einsum('ni,ni->n',v,T[ix]))[:,None]*T[ix]
                    rhs=np.full(len(ix),np.sqrt(fu))
                else:
                    v=(hl[ix]**2*xi[ix]/ll[ix])[:,None]*T[ix]-n[ix]
                    rhs=-fl/ll[ix]
                AA.extend(np.einsum('ni,nik->nk',v,J[ix]))
                bb.extend(rhs-np.einsum('ni,ni->n',v,u[ix]))
            if not AA:break
            mat=np.column_stack((np.asarray(AA),-np.ones(len(AA))))
            sol=linprog(np.r_[zero,1.],A_ub=mat,b_ub=bb,
                        bounds=[(-b,b) for b in bounds]+[(0.,None)],method='highs')
            if not sol.success:
                smallest=dict(status=int(sol.status),message=str(sol.message));break
            val=sol.x[:-1];smallest=float(sol.x[-1])
            if smallest>2*opt['cone_error']:
                # These are necessary linear supporting inequalities for the proposed sufficient cone family.
                break
        U=u+np.einsum('nik,k->ni',J,val);xi=np.einsum('ni,ni->n',U,T)
        pred=np.stack((np.einsum('ni,ni->n',U,U),s*xi,s*xi,ss),axis=1).reshape(-1,2,2)
        measured=float(np.max(abs(np.linalg.eigvalsh(pred)-1)))
        admitted=measured<=eta+4*opt['cone_error']
        records.append(dict(eta=eta,linear_rows=len(bb),support_slack=smallest,subproblem_iterations=it+1,
                            tangent_peak=residual,actual_sampled_spectral=measured,passed=bool(admitted)))
        if admitted:
            best=(val.copy().reshape(width,-1),measured);hi=min(eta,measured)
        else:lo=eta
    return best,dict(axis=axis,initial_eta=initial,angular_floor=float(np.max(abs(ss-1.))),trials=records)


def fixed_label_check(S,W,grids):
    diff=0.
    for g in grids:
        c=W.basis.radial(g.y)@W.coeff
        yy=W.basis.radial(g.y,nu=1)@W.coeff
        X,t,p=S.orbit(g.y,g.p,0.)['six'][:,:3].swapaxes(0,1)
        if W.axis<0:v=yy[:,:3]
        else:
            k=np.eye(3)[W.axis]
            v=yy[:,0,None]*np.cross(k,X-PIVOT)+yy[:,1,None]*k
        actual=W.orbit(g.y,g.p-c[:,-1],0.)['six'][:,1:3]
        expected=np.stack((t+v+yy[:,-1,None]*p,p),axis=1)
        diff=max(diff,float(np.max(abs(actual@actual.swapaxes(1,2)-expected@expected.swapaxes(1,2)))))
    return diff
