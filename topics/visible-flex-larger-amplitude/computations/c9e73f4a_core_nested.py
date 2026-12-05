"""Actual same-target knot insertion for the physical shoulder and both material coordinates."""
import numpy as np
from scipy.interpolate import BSpline
from c9e73f4a_conformal_exchange import emit
from c9e73f4a_true_core_world import Shoulder,CoreChart,fg

def insert(spline,new_knots):
    b=spline
    old,nold=np.unique(b.t,return_counts=True)
    new,nnew=np.unique(new_knots,return_counts=True)
    if not np.all(np.isin(old,new)):raise ValueError('non-nested radial grid')
    for x,count in zip(new,nnew):
        m=int(count-nold[old==x][0]) if x in old else int(count)
        if m<0:raise ValueError('non-nested knot multiplicity')
        if m:b=b.insert_knot(x,m)
    return b


def field(old,new,x,oldk,newk):
    if newk<oldk:raise ValueError('removed coordinate angular orders')
    # Trace projection is linear in the unprojected endpoint jet, so the same
    # fixed-width projection commutes with this scalar spline prolongation.
    C=old.c@x.reshape(old.c.shape[1],oldk)
    data=insert(BSpline(old.t,C,3),new.t).c
    y,_,_,_=np.linalg.lstsq(new.c,data,rcond=1e-14)
    if abs(new.c@y-data).max()>2e-12*max(1.,abs(data).max()):
        raise ArithmeticError('material trace not preserved by knot insertion')
    out=np.zeros((len(y),newk));out[:,:oldk]=y
    return out.ravel()



def prolong(g,ch,c):
    old=np.unique(g.sp.t);new=np.unique(np.r_[old,(old[:-1]+old[1:])/2])
    G=Shoulder(g.base,g.modes+2,new)
    old_ordinary=(g.z[:g.ordinary].reshape(g.na,-1)*g.scale[:,None])
    full=g.sp.c@old_ordinary
    co=insert(BSpline(g.sp.t,full,3),G.sp.t).c
    if np.any(co[:3]) or np.any(co[-3:]):raise ArithmeticError('pinned-world endpoint moved')
    zz=np.zeros((G.na,G.modes+1));zz[:,:g.modes+1]=co[3:-3]/G.scale[:,None]
    G.z=np.r_[zz.ravel(),g.z[-3:]]
    raw=ch.guide.guide.guide;nn=CoreChart(G,raw,len(ch.k)+1,40,frozen=ch);nn.guide=ch.guide
    ov,nv=ch.V.base.base,nn.V.base.base;oq,nq=ch.Q.base.base,nn.Q.base.base
    vc=field(ov,nv,c[:ch.nv],len(ch.k),len(nn.k))
    qc=field(oq,nq,c[ch.nv:ch.nv+ch.nq],len(ch.k)-1,len(nn.k)-1)
    target=c[ch.nv+ch.nq:];cc=np.r_[vc,qc,target]
    t=np.unique(np.r_[np.linspace(0.,1.,82),new,g.conformal_breaks,np.linspace(0.,4*g.base.w,9)])
    u=np.linspace(0.,np.pi/2,43);jet=np.zeros(6);material=np.zeros(6);residual=0.
    for i in range(0,len(t),3):
        v=t[i:i+3]
        jet=np.maximum(jet,[abs(x-y).max() for x,y in zip(g.world_jets(v,u),G.world_jets(v,u))])
        a,b=fg.Bank(g,ch,v,u),fg.Bank(G,nn,v,u)
        material=np.maximum(material,[abs(x-y).max() for x,y in zip(a.fields(c),b.fields(cc))])
        residual=max(residual,float(abs(a.evaluate(c)[0]-b.evaluate(cc)[0]).max()))
    if len(cc)!=nn.n or not np.array_equal(cc[nn.nv+nn.nq:],target):raise ArithmeticError('changed target coefficients')
    v=np.unique(np.r_[ch.R.t,np.linspace(0.,1.,4097)])
    aj=ch.reference(v,ch.fixed_radius,c,False)[:4];bj=nn.reference(v,nn.fixed_radius,cc,False)[:4]
    same=all(np.array_equal(a,b) for a,b in zip(aj,bj)) and nn.R is ch.R and nn.guide is ch.guide
    for k in ('L','rho','fixed_radius','hard','edge','transition','flat'):
        if getattr(ch,k)!=getattr(nn,k):same=False
    if not same or max(jet)>2e-8 or max(material)>2e-10 or residual>2e-10:
        raise ArithmeticError('nested world, gauge or reference failed to reproduce')
    emit('frozen_reference_prolonged',physical_degrees=[g.dim,G.dim],chart_degrees=[ch.nv+ch.nq,nn.nv+nn.nq],
         six_world_jets=jet,material_jets=material,native_gram_change=residual,identical_metric=same,
         physical_hard_edge=g.base.w,flat_reference_edge=ch.hard)
    return G,nn,cc
