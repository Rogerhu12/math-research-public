"""Recover L2 and physical supremum bounds for the two original low Hessian inputs."""
import numpy as np
from r633_original_material_moment_data import LD,UP,SM,FREQ,REAL_JET,known
from r633_wiener_radial_products import BASE,PULSE,TR,bank_prices,supplemental_data
from r633_height_kernel_observations import seven_height_data
from r633_saved_height_covariances import seven_originals


def branch(m,row,old,change,high,bank,shape,full):
    g=row['G']; b=row['B']; h=LD(m['nodes'][1])-LD(m['nodes'][0])
    if g['shell'] or h<=0:raise ValueError('unregistered shell or material cell')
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
    cf=w*w*iw**2*wf/amin*UP
    c0=(w*w*(D*iw**2*u+jl*LD("1.54")*iw)/amin+u)*UP
    c1=2*w*w*E*iw**2/amin*UP
    previous=change+old if full else change
    x=(w*w*previous[3]+u*w*previous[1]+cf*peak)*UP+SM
    mom,norm,ds=shape
    def average(name,loss):
        obs=np.asarray(m[name],dtype=LD)*UP
        return ((obs[0]+2*mom[:,1:]@obs[1:])/h+norm[:,None]*np.sqrt(1/h)*calibration*loss)*UP+SM
    def actual_average(name,loss,cs):
        obs=np.asarray(m[name],dtype=LD)*UP
        free=((BASE if full else 0)*norm[:,None]*loss/np.sqrt(h))*UP+SM
        paid=(obs[0]+2*mom[:,1:]@obs[1:])/h+free+xi*cs/h
        return np.minimum(average(name,loss),paid*UP+SM)
    if 'pulse' in m:
        ar=actual_average('momentL2',FREQ,m['pulse'][0])
        ai=actual_average('momentUniform',REAL_JET,m['pulse'][1])
    else:
        ar=average('momentL2',FREQ)
        ai=average('momentUniform',REAL_JET)
    B=h*ds
    fmass=np.minimum(area,B*peak)
    zforce=cf*min(LD(".00766")*h*h*peak,LD(".028")*h*area)
    v_orig=np.asarray(m['angularValue'],dtype=LD)*UP+2*FREQ*extra
    vi_orig=np.asarray(m['angularUniform'],dtype=LD)*UP+2*TR*extra
    # Projection of the arbitrary original comparison: retain its height and add its missing
    # zero-end primitive. For the true calibrated P6 trial the second term is merely slack.
    p6=np.asarray(m['p6'],dtype=LD)*UP+(2+np.sqrt(h*LD(".028")))*FREQ*extra
    p6i=np.asarray(m['p6Sup'],dtype=LD)*UP+(2*TR+np.sqrt(h*LD(".028"))*REAL_JET)*extra
    for iteration in range(96):
        z=(LD(".00766")*h*h*x+zforce)*UP+SM
        v=np.minimum(v_orig,p6+FREQ*z)*UP+SM;vi=np.minimum(vi_orig,p6i+REAL_JET*z)*UP+SM
        slopes=[];sup=[]
        for d in range(3):
            slopes.append(np.max(np.min(ar[:,None,d]+FREQ[d]*(B*x+cf*fmass),axis=0))*UP+SM)
            sup.append(np.max(np.min(ai[:,None,d]+REAL_JET[d]*B*x+cf*min(REAL_JET[d],FREQ[d]*inv*amin)*fmass,axis=0))*UP+SM)
        dt=np.array(slopes);di=np.minimum(sup,REAL_JET[0]*dt)*UP+SM
        common=jl*(LD(".72")*iw*v[1]+v[0])+iw**2*(pure+1062*xc*v[1])
        x0=w*w*(2*E*iw**2*u*v[1]+D*iw**2*v[2]+common+iw**2*reg)/amin
        y=(x0+c0*dt[0]+c1*dt[1])*UP+SM
        if y>=x:break
        x=y
    st=iw**2*(dt[1]+u*v[1]);tt=iw**2*(v[2]+u*dt[0])
    si=iw**2*(di[1]+u*vi[1]);ti=iw**2*(vi[2]+u*di[0])
    pot=jl*(LD("1.54")*iw*dt[0]+LD(".72")*iw*v[1]+v[0])
    poi=jl*(LD("1.54")*iw*di[0]+LD(".72")*iw*vi[1]+vi[0])
    high_ss=inv*iw**2*reg
    if 'multipliers' in m:
        mul=m['multipliers'][0]
        high_lower=jl*(LD('1.54')*high[1]+LD('.72')*high[2]+high[0])
        high_ss=min(high_ss,iw**2*w*w*(mul[0]*high[3]+2*mul[1]*high[4]+mul[2]*high[5]+inv*high_lower))
    other=min(REAL_JET[0]*pot/amin,inv*poi)+REAL_JET[0]/amin*iw**2*(pure+1062*xc*v[1])+high_ss
    add=high[3]+(0 if full else old[3])
    # These are the unheld low scalar jets acting against the physical signed multipliers.
    return tuple(float(z*UP+SM) for z in (min(si,REAL_JET[0]*st),st,min(ti,REAL_JET[0]*tt),tt,iw**2*wf*peak,other+add))


def source_rows(root,graphs,i,row,nodes,profiles,weights):
    if row['G']['shell']:raise ValueError('the compact support has independent physical prices')
    ws,rw,shape=weights
    ends=nodes[i:i+2]
    def fields(k,edges,radial):
        return known(root,k,edges,radial)
    m,_,_=seven_originals(graphs/f'graph--1-{i}.npz',graphs/f'graph-1-{i}.npz',i,ws,rw,fields)
    if not np.array_equal(m['nodes'],ends):
        raise ValueError('signed height observation has different physical endpoints')
    amplitudes,basis=seven_height_data(m,shape)
    bank=bank_prices(root,ends,row['G'])
    try:
        pulse,multipliers=supplemental_data(root,i,ends,row['G'])
    except ValueError as exc:
        if str(exc)!='incomplete Wiener inverse for an original radial coefficient':raise
    else:
        amplitudes.update(pulse=pulse,multipliers=multipliers)
    old,change,high=[a[i] for a in profiles]
    data=[branch(amplitudes,row,old,change,high,bank,basis,full) for full in (True,False)]
    return float(bank[0]/UP-SM),data
