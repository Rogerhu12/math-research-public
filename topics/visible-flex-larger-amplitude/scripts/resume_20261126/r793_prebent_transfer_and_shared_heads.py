"""Complete R793 shared-flare sphere on the fixed R791 material and initial metric.

theta and s are independent material coordinates. The two halves share the
same half-turn in the physical middle frame. At an exterior flare mouth the
perturbation and its full material two-jet vanish before either filled head.
"""
from functools import lru_cache
import numpy as np
from r742_tilted_disk_two_jets import J,unary,trig,gather
from r740_rolled_disk_seed import rule
import r791_prebent_lever_waist_two_jets as target
import r793_prebent_periodic_half_transfer as ode

R=target.R;P=target.P;BEND=target.BEND;FLARE=target.FLARE
LEFT=target.LEFT;RIGHT=target.RIGHT;SHIFT=target.SHIFT;WAIST=target.WAIST
HALF_WIDTH=target.HALF_WIDTH;L=target.L;SM=target.SM;D_UPPER=target.D_UPPER
profile_marks=target.profile_marks;axial_marks=target.axial_marks
end_limits=target.end_limits;offset=target.offset;disk_world=target.disk_world
normal_to_disk_material=target.normal_to_disk_material;material_radius=target.material_radius
MID=BEND/2


def angle(s,t):
    q,qp,qpp=target.clock(s.v/BEND)
    p0=unary(s,.1*(1-q),-.1*qp/BEND,-.1*qpp/BEND**2)
    d=.275*np.sin(t)**2
    return p0+d*(1+target.step(-s/FLARE)-target.step((s-BEND)/FLARE))


@lru_cache(maxsize=400)
def grid(t,order):
    knots=np.unique(np.r_[LEFT,-FLARE,0.,target.ROUND*BEND,MID,
            BEND*(1-target.ROUND),BEND,RIGHT])
    z,w=rule(order);h=np.diff(knots)
    p=angle(J(knots[:-1,None]+h[:,None]*z),t).v
    v=np.stack((np.sin(p)@w,np.cos(p)@w),axis=1)
    return knots,np.vstack((np.zeros(2),np.cumsum(h[:,None]*v,axis=0)))


def spine(s,t,order):
    if not t:return target.spine(s,0.,order)
    knots,values=grid(t,order);z,w=rule(order);x=np.clip(s.v,LEFT,RIGHT)
    i=np.clip(np.searchsorted(knots,x,side="right")-1,0,len(knots)-2)
    span=x-knots[i];psi=angle(J(knots[i,None]+span[:,None]*z),t).v
    d=span[:,None]*np.stack((np.sin(psi)@w,np.cos(psi)@w),axis=1)
    point=values[i]+d-values[-1];point[:,1]+=RIGHT
    pp=angle(J(s.v,s=1.),t);st=np.sin(pp.v);ct=np.cos(pp.v)
    point+=((s.v-x)[:,None]*np.stack((st,ct),axis=1))
    cx=unary(s,point[:,0],st,ct*pp.s);cy=unary(s,point[:,1],ct,-st*pp.s)
    cs,ss=trig(angle(s,t))
    return cx,cy,cs,ss


def carrier(chart,u,v,t,order):
    aa,bb=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float));shape=aa.shape
    e=J(aa.ravel(),s=1.);w=J(bb.ravel(),a=1.);co,si=trig(e/R)
    if chart=="cylinder":
        s=w+SHIFT;r=target.radius(s);xx,zz=r*co,r*si
    else:
        side=1 if chart.endswith("+") else -1;end=RIGHT if side>0 else LEFT
        if chart.startswith("end"):
            p,d=target.smooth_curve(w,L,target.HEAD,SM,order)
            s=end+side*p;xx,zz=(R-d)*co,(R-d)*si
        elif chart.startswith("cap"):
            pb,db=end_limits(order);s=J(np.full(len(e.v),end+side*pb))
            if "cartesian" in chart:xx,zz=e,w
            elif "normal" in chart:xx,zz=(R-db-w)*co,(R-db-w)*si
            else:xx,zz=(R-db)*w*co,(R-db)*w*si
        else:raise ValueError(chart)
    cx,cy,cp,sp=spine(s,t,order)
    return gather([cx+xx*cp,cy-xx*sp,zz],len(e.v)).reshape(shape+(6,3))


def rotate(data,phi):
    c=np.cos(phi);s=np.sin(phi)
    x,y,z=np.moveaxis(data,-1,0)
    return np.stack((c*x+s*y,-s*x+c*y,z),axis=-1)


def trial(design,t):
    amp=np.sin(t)**2
    engine=ode.extended if design.get("whole_flare",False) else ode.transfer
    return engine(float(design["alpha"]*amp),float(design["cross"]*amp),
            int(design.get("harmonic",2)),int(design["modes"]),int(design["substeps"]),
            float(design["rtol"]),float(design["atol"]),float(design.get("viscosity",0.)))


def half_correction(e,s,t,d):
    right=s>=MID;reflected=np.where(right,s,BEND-s)
    inside=reflected<BEND+FLARE
    out=np.zeros((len(e),6,3))
    if not np.any(inside):return out
    ids=np.flatnonzero(inside);x=reflected[ids];eta=np.where(right[ids],e[ids],-e[ids])
    table=trial(d,t);arg=np.clip(x,MID,BEND)
    ten=table.tensor(eta,arg)
    flank=x>BEND
    if np.any(flank):
        h=x[flank]-BEND
        edge=1-target.step(J(h/FLARE,s=1/FLARE))
        for i in range(3):
            f,fs,fss=[ten[i,j,flank].copy() for j in range(3)]
            poly=f+h[:,None]*fs+.5*h[:,None]**2*fss
            p1=fs+h[:,None]*fss
            ten[i,0,flank]=edge.v[:,None]*poly
            ten[i,1,flank]=edge.s[:,None]*poly+edge.v[:,None]*p1
            ten[i,2,flank]=edge.ss[:,None]*poly+2*edge.s[:,None]*p1+edge.v[:,None]*fss
    q=np.array([1.,-1.,-1.])
    for lane,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
        a=ten[i,j].copy()
        a[~right[ids]]*=q*(-1)**(i+j)
        out[ids,lane]=rotate(a,target.participation(t)/2)
    return out



def carrier_tensor(e,s,t,order):
    # Angular and axial products separated before differentiating, through
    # derivative (2,2) for the actual roll's C2 extension of a port.
    x=J(s,a=1.);rad=target.radius(x)
    cx,cy,cp,sp=spine(x,t,order)
    zero=J(np.zeros(len(e)))
    cc=[cx,cy,zero];nn=[rad*cp,-rad*sp,zero];zz=[zero,zero,rad]
    out=np.empty((3,3,len(e),3))
    def parts(ls,j):
        return np.stack([a.parts()[[0,2,5][j]]+np.zeros(len(e)) for a in ls],axis=1)
    for i in range(3):
        a=e/R+i*np.pi/2
        for j in range(3):
            out[i,j]=(np.cos(a)[:,None]*parts(nn,j)+np.sin(a)[:,None]*parts(zz,j))/R**i
            if not i:out[i,j]+=parts(cc,j)
    return out


def complete_change(e,x,t,order,d):
    g=trial(d,t).tensor(e,x)
    phi=target.participation(t)/2
    actual=carrier_tensor(e,x,t,order);ini=carrier_tensor(e,x,0.,order)
    zero=np.array([MID])
    old=spine(J(zero),0.,order);new=spine(J(zero),t,order)
    c0=np.array([float(old[0].v[0]),float(old[1].v[0]),0.])
    ct=np.array([float(new[0].v[0]),float(new[1].v[0]),0.])
    ini[0,0]-=c0
    diff=rotate(ini,-.05)-rotate(actual,-phi)
    diff[0,0]+=rotate(ct,-phi)
    return g+diff


def complete_correction(chart,e,v,t,d,order):
    phi=target.participation(t)/2
    if chart=="cylinder":
        s=v+SHIFT
        left=s<MID;eta=np.where(left,-e,e);x=np.where(left,BEND-s,s)
        x=np.clip(x,MID,BEND-LEFT)
        ten=complete_change(eta,x,t,order,d);flip_j=True
    elif chart.startswith("end"):
        left=np.full(len(e),chart.endswith("-"));eta=np.where(left,-e,e)
        x=np.where(left,BEND-LEFT,RIGHT)
        ten=complete_change(eta,x,t,order,d);flip_j=False
        edge=1-target.step(J(v/L,s=1/L))
        for i in range(3):
            f,fs,fss=[ten[i,j].copy() for j in range(3)]
            poly=f+v[:,None]*fs+.5*v[:,None]**2*fss
            p1=fs+v[:,None]*fss
            ten[i,0]=edge.v[:,None]*poly
            ten[i,1]=edge.s[:,None]*poly+edge.v[:,None]*p1
            ten[i,2]=edge.ss[:,None]*poly+2*edge.s[:,None]*p1+edge.v[:,None]*fss
    else:
        return np.zeros((len(e),6,3))
    out=np.empty((len(e),6,3));q=np.array([1.,-1.,-1.])
    for m,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
        a=ten[i,j].copy()
        a[left]*=q*(-1)**(i+(j if flip_j else 0))
        out[:,m]=rotate(a,phi)
    return out

def chart_jet(chart,u,v,phase=0.,order=20,design=None):
    if not phase:return target.chart_jet(chart,u,v,0.,order)
    result=carrier(chart,u,v,float(phase),order)
    if design and design.get("whole_flare") and (chart=="cylinder" or chart.startswith("end")):
        a,b=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))
        delta=complete_correction(chart,a.ravel(),b.ravel(),float(phase),design,order)
        return result+delta.reshape(a.shape+(6,3))
    if chart!="cylinder" or not design or not (design["alpha"] or design["cross"]):
        return result
    a,b=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))
    change=half_correction(a.ravel(),b.ravel()+SHIFT,float(phase),design)
    return result+change.reshape(a.shape+(6,3))


def working_status(d,t):
    if not t or not (d["alpha"] or d["cross"]):return dict(active=False)
    h=trial(d,t)
    return dict(active=True,actual_half_advance=BEND/2,actual_additional_flare_and_sleeve=(FLARE+.30 if d.get("whole_flare") else 0.),actual_waist_nfev=getattr(h,"waist_nfev",h.nfev),actual_nfev=h.nfev,
        accepted_steps=h.steps,min_trial_relative_reciprocal=h.minimum,
        numerical_curvature_regularizations=h.small_reciprocal,working_rhs_limit_calls=h.limited,
        closed_tangent_angle=h.angle_correction,working_launch_closure_residual=h.closure_residual)
