"""Independent derivatives for the Cartesian angle charts on both bridges and the signed physical objective."""
from contextlib import ExitStack,contextmanager
import numpy as np
from scipy.optimize import brentq
from r859_material_two_jets_with_variations import Jet,variable
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import field,diagnostics,VERSION,LABELS,profile
from r938_cartesian_circumference_on_the_second_buffered_bridge import Candidate,Atlas,MID
from r938_two_buffered_spaces_without_the_retired_R924_reference import (
    driver,port,rows,observer,save,EXTENSION,RING_END,L2,E)
from r917_two_Enneper_fields_and_three_registered_shoulders import tilted_at,SIX
from fractions import Fraction as Q
from r938_exact_circlewise_strain_of_the_two_cartesian_arclength_maps import certificate
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import bank,base,columns,ZERO
from r938_two_buffered_spaces_without_the_retired_R924_reference import first,DEN
from r851_native_paid_book import aid,plain
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from unittest.mock import patch


def extra(s,p,q,cols):
    D,U=profile(s)[:2];D=D[:,None,None];U=U[:,None,None];Y=field(s,p,q)
    t,t_s,t_phi=Y[1],Y[3],Y[4]
    b,b_s,b_phi=Y[2]/D,(Y[4]-Y[2]*U/D)/D,Y[5]/D
    def dot(x,y):return np.sum(x*y,axis=-1)
    vals=np.stack((dot(t,t_s),dot(t,t_phi)/D[:,:,0],dot(t_phi,b)+dot(t,b_phi),
                   dot(b,b_s),dot(b,b_phi)),axis=-1)
    J=[]
    for k in cols:
        v=field(s,p,q,np.eye(36)[k]);dt,dt_s,dt_phi=v[1],v[3],v[4]
        db,dbs,dbp=v[2]/D,(v[4]-v[2]*U/D)/D,v[5]/D
        J.append(np.stack((dot(dt,t_s)+dot(t,dt_s),(dot(dt,t_phi)+dot(t,dt_phi))/D[:,:,0],
                  dot(dt_phi,b)+dot(t_phi,db)+dot(dt,b_phi)+dot(t,dbp),
                  dot(db,b_s)+dot(b,dbs),dot(db,b_phi)+dot(b,dbp)),axis=-1).ravel())
    A=np.column_stack(J) if J else np.zeros((vals.size,0))
    G=np.stack((dot(t,t)-1,dot(t,b),dot(b,b)-1),axis=-1)
    if not np.isfinite(vals).all() or not np.isfinite(A).all():raise ValueError('nonfinite five differential rows')
    return .035*vals.ravel(),.035*A,dict(relative_gram_maxima=np.max(abs(G),axis=(0,1)).tolist(),
                 max_abs_differential_compatibility=np.max(abs(vals),axis=(0,1)).tolist(),
                 finite_spectral_clock=True,whole_surface_metric_or_reach_certified=False)


@contextmanager
def operator(out):
    with ExitStack() as stack:
        def bind(m,n,x):stack.enter_context(patch.object(m,n,x))
        bind(port,'LABELS',LABELS);bind(port,'Atlas',Atlas);bind(port,'field',field)
        bind(port,'VERSION',VERSION);bind(rows,'six',field);bind(rows,'extra',extra)
        bind(driver,'Atlas',Atlas);bind(driver,'Candidate',Candidate);bind(driver,'VERSION',VERSION)
        bind(driver,'diagnostics',diagnostics);bind(driver,'drift',extra)
        bind(observer,'CONFIG',VERSION+'/identical-physical-inputs')
        yield


def relative(x,y):
    return float(np.linalg.norm(x-y)/max(1.e-12,np.linalg.norm(x),np.linalg.norm(y)))


def on_first(s,q):
    sb=columns(s);rho,P,_=bank(sb,columns(q),None);_,D,G,_,_,_=base(sb)
    mats=np.stack([np.stack([np.broadcast_to(v.value,(len(s),1))[:,0] for v in row],axis=-1) for row in G],axis=1)
    out=[]
    for i,value in enumerate(s):
        box=first().jet(Q.from_float(float(value)))[0]
        cert=certificate(rho[ZERO][i],[v[ZERO][i] for v in P],mats[i],D.value[i,0],
                         (Q(box.lo,DEN),Q(box.hi,DEN)))
        out.append(dict(s=float(value),true_D=box.pack(),**cert))
    return out


def first_direction(out):
    s=np.array([.012,.28,.461,.805,1.09]);p=np.array([.37,1.31,2.76,5.89]);d=np.cos(np.arange(36)+.23)
    d/=np.linalg.norm(d);q=.035*np.sin(np.arange(36)+.72);y=field(s,p,q);z=field(s,p,q,d)
    checks=[]
    for h in (1.6e-5,4.e-6):
        dr=(field(s+h,p,q)-field(s-h,p,q))/(2*h)
        dp=(field(s,p+h,q)-field(s,p-h,q))/(2*h)
        dq=(field(s,p,q+h*d)-field(s,p,q-h*d))/(2*h)
        checks.append(dict(h=h,r=[relative(dr[i],y[j]) for i,j in ((0,1),(1,3),(2,4))],
                      angle=[relative(dp[i],y[j]) for i,j in ((0,2),(1,4),(2,5))],
                      q=[relative(v,w) for v,w in zip(dq,z,strict=True)]))
    data=dict(source=aid(q),checks=checks,angle=diagnostics(s,p,q),exact_circle_bounds=on_first(s,q))
    save(out/'first-Cartesian-registered-six-and-variation.json',data)
    print('R938_CARTESIAN_FIRST_DIRECTION',plain(data),flush=True)
    if max(*checks[-1]['r'],*checks[-1]['angle'],*checks[-1]['q'])>.01:
        raise ArithmeticError('first Cartesian material or control derivative mismatch')


def second_direction(port,z,a,out):
    s=np.array([float(E)/2,float(E)+.02,.31,float(L2)-.024]);p=np.array([.27,1.3,2.9,5.4])
    t=np.array([brentq(lambda x:float(port.clock.at(Jet(x)).value)-float(RING_END)-s0,
                                0.,1.,xtol=5.e-15) for s0 in s])
    q,real_a,unused=unpack(z)
    if float(a)!=real_a:raise ValueError('registered middle check uses different amplitude')
    values=port.split(q)[-1]
    control=port.names.index(MID[19]);d=np.zeros_like(values);d[control]=1.
    def world(v,scale,ang=p,tt=t):
        return port.meridians(tt,ang,a,v,control if scale else None)
    y=world(values,True);at=y['six'];delta=y['column'];checks=[]
    for h in (1.e-5,2.5e-6):
        v=(world(values+h*d,False)['six']-world(values-h*d,False)['six'])/(2*h)
        angle=(world(values,False,p+h)['six']-world(values,False,p-h)['six'])/(2*h)
        time=(world(values,False,p,t+h)['six']-world(values,False,p,t-h)['six'])/(2*h)
        checks.append(dict(h=h,control_six=[relative(u,w) for u,w in zip(v,delta,strict=True)],
                      angular=[relative(angle[i],at[j]) for i,j in ((0,2),(1,4),(2,5))],
                      material_time=[relative(time[i],at[j]) for i,j in ((0,1),(1,3),(2,4))]))
    h=tilted_at(port.clock.at(variable(t[:1,None],(1,0,0))),variable(p[None,:],(0,1,0)))
    correct=np.stack([np.stack([np.broadcast_to(v.at(i,j),(1,len(p))) for v in h],axis=-1) for i,j in SIX])
    hard=float(np.max(abs(at[:,:1]-correct)))
    one=t[2:3];arc=port.clock.at(variable(one[:,None],(1,0,0)))-float(RING_END)
    D,rho,P,anchor,report=port.world.middle_bank(columns(one),float(a),tuple(map(tuple,port.names)),
                                                columns(values),columns(np.zeros_like(values)),0.)
    ell=Q.from_float(float(arc.value[0,0]))
    if not float(E)+.04<float(ell)<float(L2)-.05:raise ValueError('selected label misses middle normalization core')
    true_r=port.world.law.law.bridges[1].jet(ell)[0]
    cert=certificate(rho[ZERO][0],[v[ZERO][0] for v in P],np.eye(3),D.value[0,0],
                     (Q(true_r.lo,DEN),Q(true_r.hi,DEN)))
    data=dict(current=aid(z),exact_middle_core_circle={**cert,'represented_s':str(ell),'true_D':true_r.pack()},t=t.tolist(),material_s_from_tilted_outer=s.tolist(),registered_angle=p.tolist(),
              real_control=list(MID[19]),checks=checks,held_open_collar_six_error=hard,actual=y['shoulder_records'])
    save(out/'second-Cartesian-open-hard-collar-and-independent-derivatives.json',data)
    print('R938_CARTESIAN_SECOND_DIRECTION',plain(dict(checks=checks,held_six_error=hard)),flush=True)
    if hard>1.e-10 or max(*checks[-1]['control_six'],*checks[-1]['angular'],*checks[-1]['material_time'])>.016:
        raise ArithmeticError('second Cartesian material or control derivative mismatch')
