"""Choose the next full rotational metric from the attainable signed-curvature interval of a genuine closed Cauchy circle."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from joined_material import member
import outgoing_circle as oc
from physical_saddle_shoulder import TrueShoulderMetric


base_radial=oc.radial


def base(old,z):
    J,h,K=base_radial(old,z)
    return np.array([np.log(J),old.R*J*h,-old.R**2*J*J*K])


def controls(p,q,r):
    if np.min(p)<=r:
        raise ArithmeticError(('angular curvature already violates focal limit',float(np.min(p))))
    lower=-1/(r*p)-q*q/(p*(p+r))
    upper=1/(r*p)-q*q/(p*(p-r))
    i,j=int(np.argmax(lower)),int(np.argmin(upper))
    return float(lower[i]),float(upper[j]),i,j


class RadialMetric:
    def __init__(self,old,z):
        self.old=old;self.R=old.R
        self.knots=[float(z)];self.data=[base(old,z)]
        self.tail=None

    def interval(self,j,t):
        a,b,c=self.data[j]
        dt=self.knots[j+1]-self.knots[j]
        dc=(self.data[j+1][2]-c)/dt
        return np.array([a+b*t+c*t*t/2+dc*t**3/6,b+c*t+dc*t*t/2,c+dc*t])

    def extend(self,z,K):
        t=z-self.knots[-1];a,b,c=self.data[-1]
        # L''=-R^2 exp(2L) K. Store one binary endpoint control, then integrate its linear interpolant.
        ce=-self.R**2*np.exp(2*(a+t*b))*K
        for j in range(5):
            v=a+b*t+t*t*(2*c+ce)/6
            ce=-self.R**2*np.exp(2*v)*K
        self.knots.append(z);self.data.append(np.array([a+b*t+t*t*(2*c+ce)/6,b+t*(c+ce)/2,ce]))

    def jets(self,z):
        if z<=self.knots[0]:
            return base(self.old,z)
        if z<=self.knots[-1]+2e-14:
            j=int(np.clip(np.searchsorted(self.knots,z)-1,0,len(self.knots)-2))
            return self.interval(j,z-self.knots[j])
        Y=base(self.old,z)
        if self.tail is None:
            raise ValueError('unbuilt tail')
        width,c=self.tail
        x=(z-self.knots[-1])/width
        if x>=1:return Y
        return Y+np.array([np.polynomial.polynomial.polyval(x,c),
            np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(c))/width,
            np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(c,2))/width**2])

    def fields(self,z):
        L,D,E=self.jets(z);J=np.exp(L)
        return J,D/(self.R*J),-E/(self.R*J)**2

    def close_cap(self,width):
        end=self.knots[-1];v=self.data[-1]-base(self.old,end)
        c=np.zeros(6);c[:3]=[v[0],width*v[1],width**2*v[2]/2]
        c[3:]=np.linalg.solve([[1,1,1],[3,4,5],[6,12,20]],[-sum(c),-c[1]-2*c[2],-2*c[2]])
        self.tail=width,c


def read_state(root,artifact,chart,n):
    path=member(root/str(artifact),f'new-outer-negative-shoulder-{chart}-{n}.npz')
    info=json.loads(path.with_suffix('.json').read_text())['history'][3]
    with np.load(path) as a:
        z=float(a['stations'][3]);p,q,_=a['state_history'][3]
        return float(a['period']),a['coordinate'].copy(),z,p.copy(),q.copy(),info['mass']


def march(g,P,chart,x,st,z,target):
    p,q,M=st;steps=0
    while z<target-3e-15:
        J,h,K=g.fields(z);d=np.sqrt(max(-K,0.))
        a,b=oc.speeds(P,chart,M,q+d*p,q-d*p,d,J,h)
        vmax=g.R*J*max(abs(a).max(),abs(b).max(),1e-12)
        dz=min(.45/(len(x)*vmax),.00024,target-z)
        p,q,M=oc.advance(g,P,chart,x,p,q,M,z,dz)
        z+=dz;steps+=1
        if not (np.isfinite(p).all() and np.isfinite(q).all() and min(p)>.1):
            raise ArithmeticError(('loss of positive chart',chart,len(x),z,float(np.nanmin(p))))
    return (p,q,M),steps


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    g0=TrueShoulderMetric()
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as a:g0.coeff[g0.free]=a['coeff'][g0.free]
    archive=cfg['four_chart_bank']
    P,x,z0,p,q,M=read_state(root,archive,'material',4096)
    stop=brentq(lambda z:base_radial(g0,z)[2],.2,.205)
    g=RadialMetric(g0,z0);oc.radial=lambda metric,z:metric.fields(z)
    st=(p,q,M);reports=[];radius=.941;closed=False
    while len(g.knots)<600:
        z=g.knots[-1];p,q,M=st
        lo,hi,i,j=controls(p,q,radius)
        if hi<=lo:break
        target=min(z+.00070,stop) if z<stop-1e-13 else z+.00070
        wanted=float(base_radial(g0,target)[2]);lo0=lo+.08*(hi-lo);hi0=hi-.08*(hi-lo)
        if target>=stop-1e-13 and lo0<=0<=hi0:chosen=0.
        else:chosen=min(-1e-9,float(np.clip(wanted,lo0,hi0)))
        if chosen<lo:break
        g.extend(target,chosen)
        st,steps=march(g,P,'material',x,st,z,target)
        diag,sm=oc.diagnose(P,'material',x,*st,g.fields(target))
        reports.append(dict(z=target,K=chosen,unconstrained=wanted,K_min=lo,K_max=hi,
                         lower_contact_s=P*x[i],upper_contact_s=P*x[j],**diag))
        if chosen==0:
            closed=True;break
        if target>.38 or diag['max_abs_kappa']>1/.928:break
    if not reports:raise ArithmeticError('no newly represented interval')
    (out/'inverse-curvature-control-from-the-true-circle.json').write_text(json.dumps(reports))
    g.close_cap(.48)
    np.savez_compressed(out/'signed-curvature-selected-outer-cap-and-regular-polar-metric.npz',
        exact_binary_knots=np.array(g.knots),L_second_controls=np.array(g.data)[:,2],evaluated_L_jets=np.array(g.data),
        tail_width=g.tail[0],evaluated_tail_power=g.tail[1],original_cap_knots=g0.knots,original_cap_coeff=g0.coeff,
        R=g.R,end_of_shoulder_to_old_cap=g0.g,closed_through_first_zero=closed)
    end=g.knots[-1];top=end+g.tail[0]
    # Only the new compact annulus changes area; the whole original polar disk survives beyond top.
    area_delta=P*g.R*quad(lambda z:g.fields(z)[0]**2-base_radial(g0,z)[0]**2,z0,top,
                         epsabs=3e-9,limit=160)[0]
    sample=np.linspace(z0,top,2049)
    K=np.array([g.fields(z)[2] for z in sample])
    print('FULLY_DEFINED_NEW_CAP_FROM_THE_TRUE_SIGNED_CURVATURE_INTERVAL',json.dumps(dict(
        original_start=z0,first_zero=closed,end=end,old_zero=stop,cap_join_finished=top,
        integrated_controls=len(g.knots),sampled_K_min=float(min(K)),sampled_K_max=float(max(K)),
        hemisphere_area_change=area_delta,last_control=reports[-1],max_controlled_curvature=max(a['max_abs_kappa'] for a in reports))),flush=True)
    for chart,n in [('material',2048),('material',4096),('mass',8192),('mass',16384)]:
        P,x,z,p,q,M=read_state(root,archive,chart,n)
        st=(p,q,M);kmax=0.;hist=[]
        for j,t in enumerate(g.knots[1:]):
            st,steps=march(g,P,chart,x,st,z,t);z=t
            diag,sm=oc.diagnose(P,chart,x,*st,g.fields(z))
            if diag['max_abs_kappa']>kmax:kmax=diag['max_abs_kappa']
            if j%10==0 or j==len(g.knots)-2:hist.append(dict(z=z,**diag))
        rec=dict(chart=chart,grid=n,first_zero=closed,end=z,final=diag,max_abs_kappa_over_controls=kmax)
        np.savez_compressed(out/f'full-new-controlled-shoulder-{chart}-{n}.npz',p=st[0],q=st[1],M=st[2],
                            s=sm,chart_coordinate=x,z=z,period=P)
        (out/f'controlled-shoulder-history-{chart}-{n}.json').write_text(json.dumps(hist))
        print('INDEPENDENT_STORED_PERIODIC_SHAPE_AT_THE_NEW_CAP_EXIT',json.dumps(rec),flush=True)


if __name__=='__main__':main()
