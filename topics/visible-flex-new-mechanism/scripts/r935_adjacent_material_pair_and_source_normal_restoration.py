"""Repair an actual adjacent-circle ball pair while fixing its source point and both source tangents."""
import numpy as np
from r935_exact_center_curvature_correction_on_the_actual_shell import Repaired,cut
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,closest_signed,diameter_pair


def proposals(S,grids,rules,protected_y=1.):
    bad=[]
    for n,g in enumerate(grids):
        zero=Phase(S,g,0.);D,pair=diameter_pair(zero.base[:,0]);tau=.03*D
        for beta in g.phases:
            H=zero if beta==0 else Phase(S,g,beta)
            for sign,target,violation in closest_signed(H.base,D):
                ix=np.flatnonzero(violation>rules['minimum_squared_violation'])
                for a in ix[np.argsort(violation[ix])[-3:]]:
                    b=int(target[a]);a=int(a)
                    if min(H.iy[a],H.iy[b])<0 or H.sign[a]!=H.sign[b]:continue
                    ya,yb=H.y[H.iy[[a,b]]];pa,pb=H.p[H.ip[[a,b]]]+beta
                    dp=(pb-pa+np.pi)%(2*np.pi)-np.pi;dmat=np.array([yb-ya,dp])
                    if max(ya,yb)>=protected_y or min(ya,yb)<=0 or np.all(dmat==0.):continue
                    t=H.base[a,1:3];z=H.base[b,0]-H.base[a,0];dd=z@z
                    if dd<=1e-26:continue
                    N=np.cross(t[0],t[1]);N/=np.linalg.norm(N)
                    g0=t@t.T;length=np.sqrt(dmat@g0@dmat)
                    if length<1e-10:continue
                    cov=g0@dmat/length;k=N@z-sign*tau
                    cs,ss=np.cos(beta),np.sin(beta)
                    nx,ny,nz=N;up=np.array([cs*nx-ss*ny,ss*nx+cs*ny,H.sign[a]*nz])
                    bad.append(dict(source=a,target=b,sign=sign,y=float(ya),p=float(pa%(2*np.pi)),dy=float(dmat[0]),dp=float(dp),
                        world_normal=N.tolist(),normal=up.tolist(),covector=cov.tolist(),length=float(length),D=float(D),
                        beta=float(beta),grid=n,violation=float(violation[a]),k=float(k),dd=float(dd),
                        speed=np.sqrt(np.diag(g0)).tolist(),hemisphere=int(H.sign[a]),diameter_pair=list(map(int,pair))))
    bad.sort(key=lambda v:-v['violation']);offers=[]
    for width in rules['widths']:
        patches=[];events=[]
        for b in bad:
            y,p=b['y'],b['p'];sy,sp=b['speed']
            wy=min(width/sy,.8*y,.8*(protected_y-y));wp=min(width/sp,1.)
            if wy<1.2*abs(b['dy']) or wp<1.2*abs(b['dp']) or wy<1e-7:continue
            if any(abs(c['y']-y)<=c['wy']+wy and abs((c['p']-p+np.pi)%(2*np.pi)-np.pi)<=c['wp']+wp for c in patches):continue
            v=cut(b['dy'],wy)[0]*cut(b['dp'],wp)[0]
            sig=.33*width;q=b['length'];shape=-sig*sig*np.expm1(-q*q/(2*sig*sig))*v
            if shape<=1e-15:continue
            goal=rules['clearance_fraction']*b['dd'];amount=goal+b['violation'];k=b['k']
            h=np.copysign(amount/(np.sqrt(k*k+amount)+abs(k)),k if k else 1.)
            lam=h/shape
            if abs(lam)>rules['curvature_trust']:continue
            patches.append(dict(y=y,p=p,wy=float(wy),wp=float(wp),sigma=float(sig),
                                covector=b['covector'],normal=b['normal'],**{'lambda':float(lam)}))
            events.append(dict(b,scalar_displacement=float(h),fixed_radius_goal=float(goal)))
            if len(patches)>=rules['limit']:break
        if not patches:continue
        for factor in rules['fractions']:
            use=[dict(e,**{'lambda':e['lambda']*factor}) for e in patches]
            trial=Repaired(S,use);debit=0.;fixed=0.;tags=[]
            for e in events:
                n=e['grid'];b=e['beta'];old=Phase(S,grids[n],b);now=Phase(trial,grids[n],b)
                i,j=e['source'],e['target'];a=now.base[i];tau=.03*e['D'];v=e['sign'];N=np.array(e['world_normal'])
                fixed=max(fixed,float(np.max(abs(a-old.base[i]))))
                z=now.base[j,0]-a[0];got=float(z@z-2*v*tau*(z@N));h=factor*e['scalar_displacement']
                predicted=-e['violation']+2*h*e['k']+h*h
                debit=max(debit,abs(got-predicted));tags.append(dict(e,predicted=float(predicted),actual=got))
            if max(debit,fixed)>1e-9:raise ArithmeticError('actual centered physical ball repair disagrees with its finite response')
            offers.append((trial,use,dict(width=width,factor=factor,real_pairs=tags,source_first_jet=fixed,quadratic_debit=debit)))
    return offers
