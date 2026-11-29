"""Preserve half of the actual protected four-corner surplus on each physical step."""
import numpy as np
from continuous_dwell_material_jets import tanh,cos,sin,sqrt,dot,pick,clipclock
from continuous_dwell_positive_fibre import vertices,arc_frames,reserved,four,product


def geometry(raw,world,G):
    a=[tanh(j) for j in raw[:5]]
    lo,hi=world.yaw_range;theta=(lo+hi)/2+(hi-lo)*a[0]/2
    spread={"short-gc":.045,"middle-gc":.085,"long-gc":.14}[world.family]
    desired=[spread*a[3],spread*a[4]]
    g=[theta,.28*a[1],.28*a[2],theta*0,theta*0]
    def remainder(g,step=None):
        V=vertices(g);arcs=arc_frames(V)
        m,v,dm,dv=reserved(V,arcs,step)
        return four(theta,[world.central-m,*[x-y for x,y in zip(G,v)]]),four(theta,[-dm,*[-x for x in dv]])
    m,_=remainder(g)
    use=product([clipclock((x-.001)/.001) for x in m])
    active=use.v.real>0
    step=[y/12 for y in desired];sq=dot(step,step)
    C=1/cos(theta);S=1/sin(theta)
    constants=[.8+1.7*(1+C)]*2+[1.7*(C+S)]*2
    # Each reported ratio uses two independently evaluated endpoint masses.
    # The observation arrays carry no derivatives and never select a step.
    protected=use.v.real==1.
    measured=[]
    previous=None
    def record(w):
        nonlocal previous
        current=np.stack([(v-u/4).v.real for v,u in zip(w,m)],axis=-1)
        if previous is not None and np.any(protected):
            before=previous[protected];after=current[protected]
            measured.append((float(np.min(after/before)),float(np.min(after)),
                             float(np.max(.5*before-after))))
        previous=current
    for _ in range(12):
        w,wp=remainder(g,step)
        record(w)
        surplus=[pick(active,x-y/4,1.) for x,y in zip(w,m)]
        if any(np.any(z.v.real<=0) for z in surplus):raise ArithmeticError("true retained four-corner margin vanished")
        A=sqrt(1.e-24+sum((x/y)**2 for x,y in zip(wp,surplus)))
        B=sqrt(1.e-24+.5*sq*sum(x/y for x,y in zip(constants,surplus)))
        reciprocal=1/(1+A+B)
        factor=.5*reciprocal*(1+reciprocal)
        for i in range(2):g[3+i]+=step[i]*factor
    for i in range(2):g[3+i]=use*g[3+i]+(1-use)*desired[i]
    V=vertices(g);arcs=arc_frames(V);mass,vec,_,_=reserved(V,arcs)
    rhs=[world.central-mass,*[a-b for a,b in zip(G,vec)]]
    after=four(theta,rhs)
    record(after)
    diagnostics=dict(protected_label_count=int(np.count_nonzero(protected)),
                     requested_label_count=int(protected.size))
    if measured:
        initial=np.stack([v.v.real for v in m],axis=-1)[protected]
        diagnostics.update(minimum_actual_step_surplus_ratio=min(x[0] for x in measured),
            minimum_actual_twelve_step_surplus=min(x[1] for x in measured),
            maximum_half_previous_surplus_minus_next=max(x[2] for x in measured),
            minimum_actual_final_surplus_over_initial=float(np.min(previous[protected]/(.75*initial))),
            minimum_actual_final_surplus=float(np.min(previous[protected])))
    return theta,V,arcs,rhs,m,after,diagnostics
