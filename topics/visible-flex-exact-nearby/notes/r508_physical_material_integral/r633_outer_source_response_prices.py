"""Independent physical Hss evaluation after the local Dirichlet comparison."""
import numpy as np
from r633_original_material_moment_data import LD,UP,SM,REAL_JET,FREQ
from r633_wiener_radial_products import BASE,PULSE,TR
from r633_const_dirichlet import extremal_fields

def outer_price(m,row,old,change,high,bank,full,starting):
    g=row['G']; b=row['B']; h=LD(m['nodes'][1])-LD(m['nodes'][0])
    if g['chi'] or g['shell'] or h<=0:raise ValueError('unregistered shell or material cell')
    amin,A,E,D,inv=bank;w,iw,u,K,J=[LD(g[k])*UP for k in ('w','iw','u','K','J')]
    W=LD(g['W'])/UP; peak=LD(row['F'][1])*UP; area=LD(row['F'][0])*UP
    # Both branches may use the triangle bound on original plus change.
    eta=LD("6.844603e-14");kappa=LD("1.209014e-14")
    xi=LD("1.879753e-8") if full else LD("1.729374e-8")
    calibration=(BASE if full else 0)+xi*PULSE
    extra=(BASE if full else 0)+max(LD(0),xi-LD("1.729374e-8"))*PULSE
    gp=eta*LD("24.2")*int(g['active']);gpp=eta*2502*w*w*int(g['active']);gam=eta*LD(g['g'])*UP
    X=LD(b['X'])*UP+LD(".010301");M=LD(b['M'])*UP+LD(".00001801");C=LD(b['C'])*UP+LD(".00001001")
    jl=J*(2*K+3*peak/W);xc=int(g['chi'])*J*peak/LD(".242")
    ft=gpp/np.sqrt(W)+gp*J*w*(LD("1.54")*X+LD(".72")*M)
    metric=gp*J*w*(LD("1.54")*C+LD(".72")*M)+2*gam*w*w*J*(X+C+2*K*LD("2.23"))
    rel=gam*(1+6*LD("2.23")/W)+int(g['chi'])*(2*gam*(1+1/LD(".242"))+gp*iw*LD("1.54")/LD(".242"))
    metric+=w*w*J*rel*peak+kappa*min(66,2*(LD(b['w'])*UP)**2*LD(b['J'])*UP)
    reg=w*w*(A*high[3]+2*E*high[4]+D*high[5]+jl*(LD("1.54")*high[1]+LD(".72")*high[2]+high[0]))
    pure=ft+metric+w*w*1062*xc*iw*high[2]
    # F_A enters both operators; only the direct original Gauss right-hand side disappears for the change.
    wf=w*w*J if full else LD(0)
    previous=change+old if full else change
    # starting was produced by the original kernel as
    # (min(low, previous) + high + possibly old)*UP+SM. The following
    # subtraction removes those literal additions from an algorithmic price.
    # Even a binary64 round-trip is covered by the displayed entrywise radius.
    added=high+(0 if full else old)
    paid=np.minimum(previous,(np.maximum(0,starting-added)+LD('8e-15')*(abs(starting)+added)+SM)*UP)
    tau=min(w*paid[1],w*w*paid[6])*UP+SM
    theta=min(w*paid[2],w*w*paid[7])*UP+SM
    dt=np.array([tau,(w*w*paid[4]+u*theta)*UP+SM,LD(0)])
    vi=np.array([paid[0],theta,(w*w*paid[5]+u*tau)*UP+SM])
    v=np.minimum(vi,np.array(m['angularValue'],dtype=LD)*UP+2*FREQ*extra)
    vi=np.minimum(vi,np.array(m['angularUniform'],dtype=LD)*UP+2*TR*extra)
    v,vi,dt,di=extremal_fields(m,row,h,full,xi,extra,TR,amin,A,E,D,w,iw,u,J,jl,pure,reg,wf,v,vi,dt,dt.copy())
    st=iw**2*(dt[1]+u*v[1]);tt=iw**2*(v[2]+u*dt[0])
    si=iw**2*(di[1]+u*vi[1]);ti=iw**2*(vi[2]+u*di[0])
    pot=jl*(LD("1.54")*iw*dt[0]+LD(".72")*iw*v[1]+v[0])
    poi=jl*(LD("1.54")*iw*di[0]+LD(".72")*iw*vi[1]+vi[0])
    mul,ratio,diff=m['multipliers']
    cross=2*min(E*min(REAL_JET[0]*st/amin,inv*si),
                ratio[0]*min(si,REAL_JET[0]*st)+diff[0]*min(REAL_JET[0]*st/amin,inv*si))
    ang=min(D*min(REAL_JET[0]*tt/amin,inv*ti),
            ratio[1]*min(ti,REAL_JET[0]*tt)+diff[1]*min(REAL_JET[0]*tt/amin,inv*ti))
    ss=cross+ang
    ss+=min(REAL_JET[0]*pot/amin,inv*poi)
    high_lower=jl*(LD("1.54")*high[1]+LD(".72")*high[2]+high[0])
    high_ss=min(inv*iw**2*reg,iw**2*w*w*(mul[0]*high[3]+2*mul[1]*high[4]+mul[2]*high[5]+inv*high_lower))
    ss+=REAL_JET[0]/amin*iw**2*(pure+1062*xc*v[1])+high_ss+inv*iw**2*wf*peak
    low=np.asarray([vi[0],iw*di[0],iw*vi[1],ss,min(si,REAL_JET[0]*st),
                    min(ti,REAL_JET[0]*tt),iw**2*di[0],iw**2*vi[1]])*UP+SM
    return (np.minimum(low,previous)+added)*UP+SM
