#!/usr/bin/env python3
"""Generate closed inputs whose regular first waist field is known exactly.

This is a new function-parameterized geometry. It never transports an old
cone, searches for a first pole root, or changes a reference between bending
times. It evaluates the signed cubic on each physical initial surface, ranks
true initial size/curvature, and independently re-solves promising new inputs.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import qmc
import r938_two_separated_negative_turns_and_a_new_small_polar_disk as old

K=2.;WAIST=.1175
NAMES=['first_rate','middle_rate','last_valley','length1','length2','length3','length4','first_plateau']


def pieces(P):
    a,b,c,l,m,n,f,pl=P.T;z=0*a
    return [(z,z,z+.006),(z,a,l),(a,a,pl),(a,b,m),(b,c,n),(c,z+1,f)]


def wave(x,lo,hi,length,J):
    S=x**3*(10-15*x+6*x*x);der=30*x*x*(1-x)**2
    prim=x**4*(2.5-3*x+x*x)
    w=lo+(hi-lo)*S
    return w,w*w-(hi-lo)*der/(K*length),np.exp(-K*(J+length*(lo*x+(hi-lo)*prim)))


def field(Y,w,q,A,chi2=None):
    y,v,z=Y[:3];base=np.stack((v,q*y,1/y**2))
    if chi2 is None:return base
    a0,a4,b4,h4,g4,i0,i4,h6,g6,h8,g8=Y[3:]
    den=chi2+v*v; inv=den/chi2; C=y*v/den; B=-w*A
    W0=.5*inv*(B*B+q*A*A);W4=.5*inv*(q*A*A-B*B)
    W32=inv*(B*b4+2*q*A*(a0+a4/2)-A*(W0+W4/2))
    W32h=inv*(B*g4+q*A*h4);wt=4*A-2*C*B
    return np.vstack((base,-C*W0,4*b4-C*W4,4*(q*a4-W4),4*g4,4*q*h4,
                      wt*W32,wt*W32h,6*g6,6*q*h6,8*g8,8*q*h8))


def evolve(P,N,chi2=None,exact=False):
    count=len(P);Y=np.zeros((3 if chi2 is None else 14,count));Y[0]=1.;J=np.zeros(count)
    if chi2 is not None:Y[[6,10,12]]=1
    geom=dict(maxrad=np.hypot(1.,WAIST)+0*J,kap=1+0*J,miny=1+0*J)
    def sample(Q,q):
        if chi2 is None:return
        y,v,z=Q[:3];den=chi2+v*v;chi=np.sqrt(chi2)
        geom['maxrad']=np.maximum(geom['maxrad'],np.hypot(1/y,WAIST+chi*z))
        cur=np.maximum(chi*y/np.sqrt(den),chi*abs(q)*y**3/den**1.5)
        geom['kap']=np.maximum(geom['kap'],cur);geom['miny']=np.minimum(geom['miny'],y)
    for lo,hi,length in pieces(P):
        if exact:
            if count!=1:raise ValueError('independent solver is scalar')
            def fun(x,Z):return (field(Z[:,None],*wave(x,lo,hi,length,J),chi2)*length).ravel()
            iv=solve_ivp(fun,(0,1),Y.ravel(),method='DOP853',rtol=3e-12,atol=3e-14,max_step=1/25,dense_output=True)
            if not iv.success:raise ValueError(iv.message)
            if chi2 is not None:
                for x in np.linspace(0,1,N+1):sample(iv.sol(x)[:,None],wave(x,lo,hi,length,J)[1])
            Y=iv.y[:,-1,None]
        else:
            dt=length/N
            for i in range(N):
                x=i/N;wa=wave(x,lo,hi,length,J);wb=wave(x+.5/N,lo,hi,length,J);wc=wave(x+1/N,lo,hi,length,J)
                f1=field(Y,*wa,chi2);f2=field(Y+dt*f1/2,*wb,chi2);f3=field(Y+dt*f2/2,*wb,chi2)
                f4=field(Y+dt*f3,*wc,chi2);sample(Y,wa[1]);sample(Y+dt*f2/2,wb[1])
                Y+=dt*(f1+2*f2+2*f3+f4)/6
            sample(Y,wc[1])
        J=J+length*(lo+hi)/2
    return Y,np.exp(-K*J),geom


def values(P,N=36,exact=False):
    first,ad,_=evolve(P,N,None,exact);y,v,z=first;H=y*y-v*v
    good=(H>0)&(y>0)&(v/y>-1)&(v/y<1)
    ids=np.flatnonzero(good);out=[]
    if len(ids)==0:return [None]*len(P)
    ref=P[ids];H=H[ids];chi=np.sqrt(H)
    Y,ad,geo=evolve(ref,N,H,exact);y,v,z,a,b,f,h,j,ip,ih,h6,g6,h8,g8=Y
    d=np.arccos(v/y);R=1/chi;pole=WAIST+chi*z+R*(1-v/y)
    # The unit sphere after the common homothety has the exact Cartesian
    # polynomial disk particular already audited by the previous physical solver.
    p=old.spherical_integrals(ad,b,d);der=old.spherical_integrals(ad,b+h,d)-p
    rh=4*(h+j);rf=4*(b+f)
    with np.errstate(divide='ignore',invalid='ignore'):
        c4=-rf/rh;integral=ip+p+c4*(ih+der)
    kap=np.maximum(geo['kap'],chi);D=2*np.maximum(geo['maxrad'],abs(pole))
    data=dict(disk_angle=d,physical_sphere_radius=R,physical_pole_z=pole,
        D_sample=D,curvature_sample=kap,scaled_curvature=D*kap/10,
        terminal_waist_macro_if_reached=.718175/D,minimum_Y=geo['miny'],chi=chi,
        first_seam_A=ad,first_seam_F_physical=-2*R*ad,
        R4_unit=rh,R6_unit=6*(h6+g6),R8_unit=8*(h8+g8),waist4=c4,
        cube_unit=integral,annulus_I=ip+c4*ih,disk_I=p+c4*der,
        continuous_cubic_numerator=(ip+p)*rh-(ih+der)*rf,
        A4_at_seam=b+c4*h)
    if exact:
        test=np.array([1.,0.]);J=np.zeros(1)
        for lo,hi,width in pieces(ref):
            def independent(x,U):
                w,Q,aa=wave(x,lo,hi,width,J)
                return width[0]*np.array([U[1],4*float(Q[0])*U[0]])
            sol=solve_ivp(independent,(0,1),test,method='DOP853',rtol=1e-12,atol=1e-14,max_step=1/20)
            if not sol.success:raise ValueError(sol.message)
            test=sol.y[:,-1];J=J+width*(lo+hi)/2
        data['independently_integrated_first_A_minus_formula']=test[0]-ad
        data['independently_integrated_first_Robin_unit']=test[1]+2*ad
    vv=[None]*len(P)
    for q,i in enumerate(ids):
        item={k:float(v[q]) for k,v in data.items()}
        if all(np.isfinite(list(item.values()))):vv[i]=item
    return vv


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',default='r938_exact_first_functional_inputs.json')
    ap.add_argument('--state-dir',default='r938_exact_first_functional_inputs_states');ap.add_argument('--power',type=int,default=11)
    args=ap.parse_args();start=time.perf_counter_ns();dest=Path(args.state_dir);dest.mkdir(parents=True,exist_ok=True)
    u=qmc.Sobol(8,scramble=True,seed=93821).random_base2(args.power)
    # Half the material rows use the automatic |w|<=1 theorem. The
    # extended half must satisfy the explicitly tested positive round-tail invariant.
    P=np.empty_like(u);z=np.arange(len(u))%2==0
    P[:,0]=np.where(z,-u[:,0],-3.7*u[:,0]);P[:,1]=np.where(z,.12+.88*u[:,1],-.2+2.2*u[:,1])
    P[:,2]=np.where(z,-.95+1.7*u[:,2],-2.3+3.*u[:,2])
    for j,(l,h) in enumerate(((.06,1.35),(.07,1.25),(.06,1.05),(.10,1.35)),3):
        P[:,j]=l*(h/l)**u[:,j]
    P[:,7]=.006+.47*u[:,7]**2
    simple=np.array([[0.,.35,.65,L,L,L,L,.01] for L in (.18,.35,.55,.8)])
    P=np.vstack((simple,P))
    ans=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),exact_first_mode='A=exp(-2 integral w), F=-2 w A/chi in unscaled geometry',
        names=NAMES,new_rows=len(P),old_first_root_searches=0,previous_cones_or_positions_reused=0,fixed_refinements=[],crossing_trials=[])
    def save():
        ans['elapsed_ns']=time.perf_counter_ns()-start;old.flat.save(args.output,ans)
    save();V=[]
    for group in np.array_split(P,max(1,len(P)//256)):V+=values(group,32)
    rng=np.random.default_rng(938037); ranges=np.ptp(P,axis=0)
    optlower=np.array([-4.5,-.5,-2.5,.035,.035,.035,.06,.002])
    optupper=np.array([0.,2.5,1.2,1.8,1.55,1.5,1.75,.75]);ans['adaptive_geometry']=[]
    for radius in (.13,.075,.038):
        ids=[i for i,v in enumerate(V) if v is not None]
        if not ids:break
        best=sorted(ids,key=lambda i:V[i]['D_sample']+4*max(0.,V[i]['scaled_curvature']-.99))[:8]
        proposal=np.clip(np.repeat(P[best],16,axis=0)+rng.normal(size=(16*len(best),8))*ranges*radius,optlower,optupper)
        proposal=np.unique(proposal,axis=0);vv=values(proposal,40);P=np.vstack((P,proposal));V.extend(vv)
        ans['adaptive_geometry'].append(dict(radius=radius,new_rows=len(proposal),prior_best=best));save()
    ans['new_rows']=len(P)
    ids=[i for i,v in enumerate(V) if v is not None]
    if not ids:ans['status']='no positive round-tail invariant';save();return
    good=[i for i in ids if V[i]['scaled_curvature']<1];mac=[i for i in good if V[i]['terminal_waist_macro_if_reached']>.3]
    def rank(i):
        s=V[i];return (s['scaled_curvature']>=1 or s['terminal_waist_macro_if_reached']<=.3,
             max(0.,s['scaled_curvature']-1)+max(0.,.3-s['terminal_waist_macro_if_reached'])*3,
             abs(s['cube_unit'])/(1+abs(s['annulus_I'])+abs(s['disk_I'])))
    keep=sorted(ids,key=rank);allkeys=list(V[ids[0]])
    fname=dest/'inverse_functional_input_rows.npz'
    np.savez_compressed(fname,parameters=P[ids],ids=ids,names=NAMES,**{k:np.array([V[i][k] for i in ids]) for k in allkeys})
    ans.update(positive_tail=len(ids),sampled_thick=len(good),conditional_macro_and_thick=len(mac),
        conditional_macro_and_thick_cubic_signs=[sum(V[i]['cube_unit']<0 for i in mac),sum(V[i]['cube_unit']>0 for i in mac)],
        sampled_thick_maximum_conditional_macro=max([V[i]['terminal_waist_macro_if_reached'] for i in good],default=None),
        state=dict(name=fname.name,sha256=hashlib.sha256(fname.read_bytes()).hexdigest()))
    save()
    chosen=list(dict.fromkeys(keep[:3]+sorted(good,key=lambda i:-V[i]['terminal_waist_macro_if_reached'])[:2]+
                              sorted(ids,key=lambda i:V[i]['scaled_curvature'])[:2]))
    for i in chosen:
        same=[values(P[i:i+1],N)[0] for N in (64,160)];fine=values(P[i:i+1],320,True)[0]
        ans['fixed_refinements'].append(dict(index=i,parameters=P[i].tolist(),coarse=V[i],repeat=same,independent_DOP853=fine));save()
    # Bracket along genuine physical interpolations between nearby new choices.
    # Matching an R4 pole by a sign flip would not certify a cubic zero.
    use=mac if len(mac)>=4 else (good if len(good)>4 else ids)
    Pscale=np.maximum(np.ptp(P,axis=0),.001);pairs=[]
    for i in use:
        if V[i]['cube_unit']<=0:continue
        neg=[j for j in use if V[j]['cube_unit']<0 and V[j]['R4_unit']*V[i]['R4_unit']>0]
        if not neg:continue
        ds=np.linalg.norm((P[neg]-P[i])/Pscale,axis=1);j=neg[int(np.argmin(ds))];pairs.append((float(ds.min()),i,j))
    for _,i,j in sorted(pairs)[:5]:
        record=dict(endpoints=[i,j]);ans['crossing_trials'].append(record)
        def val(x,exact=False):
            q=(1-x)*P[i]+x*P[j];d=values(q[None],200 if exact else 96,exact)[0]
            if not d or d['R4_unit']*V[i]['R4_unit']<=0:raise ValueError('round-tail or fourfold nonresonant branch lost')
            return d
        try:
            te=brentq(lambda t:val(t)['cube_unit'],0,1,xtol=2e-11)
            a=max(0.,te-.012);b=min(1.,te+.012)
            tf=brentq(lambda t:val(t,True)['cube_unit'],a,b,xtol=2e-12)
            record.update(t=tf,parameters=((1-tf)*P[i]+tf*P[j]).tolist(),same_physical=val(tf,True))
        except (ValueError,FloatingPointError) as ex:record['failure']=str(ex)
        save()
    ans['status']='completed physically generated exact-first family';save()
    print(json.dumps({k:ans[k] for k in ('new_rows','positive_tail','sampled_thick','conditional_macro_and_thick',
                                          'conditional_macro_and_thick_cubic_signs','elapsed_ns')}),flush=True)


if __name__=='__main__':main()
