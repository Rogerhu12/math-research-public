"""Keep the exact polar normal germ while independently changing or refining its meridian."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares,brentq
from scipy.special import ellipe
import core
import oblate as ob

CASE=os.environ.get('CAP_CASE','restore')
OUT=core.OUT
OLD_PROFILE=ob.profile
OLD_ENVELOPE=ob.polar_envelope
HEIGHT,BEND=(.60,0.) if CASE=='restore' else (.72,.25)
C=float(ellipe(1-HEIGHT**2))
ob.HEIGHT=HEIGHT
ob.MERIDIAN=core.HALF=C


def profile(s,L):
    P,p,ps,d=OLD_PROFILE(s,L)
    ix=s>C
    if BEND and np.any(ix):
        z=(s[ix]-C)/L
        def angle(x):
            k=np.pi*x
            return np.pi/2+L/(np.pi*HEIGHT**2)*(np.sin(k)+BEND*(np.sin(2*k)-2*np.sin(k)))
        a=angle(z)
        p[ix]=np.cos(a)
        d[ix]=np.sin(a)
        ps[ix]=-d[ix]*(np.cos(np.pi*z)+BEND*(2*np.cos(2*np.pi*z)-2*np.cos(np.pi*z)))/HEIGHT**2
        P[ix]=1+L*z*(np.cos(angle(z[:,None]*(1+core.LN)/2))@core.LW)/2
    return P,p,ps,d


ob.profile=core.profile=profile


def envelope(s,L):
    P,p,ps,d=profile(s,L)
    pm=profile(np.array([C+L]),L)[0][0]
    return 1-s/pm,np.full(len(s),-1/pm),-d*d/(1+p)-(s*p-P)/pm


ob.polar_envelope=envelope
LEVELS=[(30,23,8),(42,32,10),(54,43,12)]


def transfer_gauge(old,x,new):
    # Match b(s,v) in the new exact pole gauge, including all resolved modes.
    L=x[-1]; t=x[-2]
    s=np.linspace(.00001,C+L,420)
    v=2*np.pi*np.arange(512)/512
    S=np.sin(v[:,None]*new.n)
    oldB=old.matrices(s,L)[0]@x[:-2].reshape(old.nm,-1).T
    scaled_pole=(OLD_ENVELOPE(s,L)[0]-envelope(s,L)[0])[:,None]
    values=oldB@np.sin(v[:,None]*old.n).T+scaled_pole*ob.pole_angle(v,t)[0]
    c=np.linalg.lstsq(new.matrices(s,L)[0],(2/512)*values@S,rcond=None)[0].T
    return np.r_[c.ravel(),t,L]


def physical(m,x,label,full=False,keep=False):
    ns,nu=(288,336) if full else (180,240)
    row=ob.audit(m,x,label,ns=ns,nu=nu,keep=True)
    path=OUT/(label+'.npz')
    with np.load(path) as z:
        I=np.unravel_index(np.argmax(z['actual_max_curvature'][1:]),z['actual_max_curvature'][1:].shape)
        i,j=I[0]+1,I[1]
        row['peak_kappa_s_u']=[float(z['s'][i]),float(z['u'][j])]
        G=z['actual_gram'][1:]
        a,b,c=np.moveaxis(G,-1,0)
        err=(abs(a+c-2)+np.sqrt((a-c)**2+4*b*b))/2
        i,j=np.unravel_index(np.argmax(err),err.shape)
        row['peak_gram_s_u']=[float(z['s'][i+1]),float(z['u'][j])]
    if not keep:path.unlink()
    return row


def correct(r,cur,prev,step):
    sec=cur-prev; m=r.m
    c=sec[:-2].reshape(m.nm,-1)
    B=m.working(float(cur[-1]))[0][0]
    grad=np.r_[((B.T@(B@c.T)/(2*len(B))).T+1e-7*c).ravel(),12*sec[-2],sec[-1]]
    n=np.sqrt(sec@grad)
    g=grad/n;pred=cur+step*sec/n
    sol=least_squares(lambda v:np.r_[r.calc(v),6*(g@(v-pred))],pred,
                      jac=lambda v:np.vstack([r.J(v),6*g]),
                      bounds=(np.r_[np.full(m.size,-np.inf),-.90,.32],np.r_[np.full(m.size,np.inf),.90,1.32]),
                      x_scale='jac',max_nfev=27,ftol=3e-13,xtol=3e-13,gtol=3e-12)
    return sol.x,sol,float(g@(sol.x-pred))


def fixed(r,start):
    t=start[-2]; m=r.m
    def unpack(z):return np.r_[z[:-1],t,z[-1]]
    def J(z):
        A=r.J(unpack(z));return np.column_stack([A[:,:-2],A[:,-1]])
    sol=least_squares(lambda z:r.calc(unpack(z)),np.r_[start[:-2],start[-1]],jac=J,
                      bounds=(np.r_[np.full(m.size,-np.inf),.32],np.r_[np.full(m.size,np.inf),1.32]),
                      x_scale='jac',max_nfev=32,ftol=2e-13,xtol=2e-13,gtol=2e-12)
    return unpack(sol.x),sol


def main():
    rows=[]; data={}
    def record(row,x,m):
        row.update(height=HEIGHT,bend=BEND)
        rows.append(row)
        name=row['case'];data[name]=x;data[name+'-basis']=np.array([m.nc,m.nb,m.nm])
        np.savez_compressed(OUT/'complete-static-controls.npz',**data)
        (OUT/'refinement-summary.json').write_text(json.dumps(rows,indent=2))
        print('PHYSICAL_OBLATE '+json.dumps(row),flush=True)
    m=ob.Model(*LEVELS[0]);r=ob.Residual(m);level=0
    if CASE=='restore':
        with np.load(os.environ['INITIAL_FIELD']) as z:
            old=ob.Model(*z['regular-pole-arc-01-basis'])
            prev=transfer_gauge(old,z['regular-pole-fixed-25'],m)
            x=transfer_gauge(old,z['regular-pole-arc-01'],m)
    else:
        eig=brentq(ob.initial_response,.91,1.04,xtol=2e-11)
        prev=np.r_[np.zeros(m.size+1),eig]
        x=ob.guess(m,.006,eig)
    x,sol=fixed(r,x)
    base=physical(m,x,'gauge-refined-initial',keep=True)
    record(base,x,m)
    cur=x;step=.013;accepted=0
    for attempt in range(30):
        x,sol,arc_error=correct(r,cur,prev,step)
        name='state-%02d-level-%d'%(attempt,level)
        try:
            row=physical(m,x,name)
        except (ValueError,np.linalg.LinAlgError) as e:
            record(dict(case=name,error=str(e),L=float(x[-1]),amplitude=float(x[-2])),x,m)
            break
        row.update(nfev=sol.nfev,arc=step,arc_error=arc_error)
        record(row,x,m)
        geometry=row['focal_product']>=9.92
        if geometry or row['maximum_metric']>=7.5e-7 or (accepted+1)%5==0:
            held=physical(m,x,name+'-held',full=True,keep=True)
            record(held,x,m)
        else:
            held=row
        if held['maximum_metric']>9.6e-7:
            if level+1==len(LEVELS):
                print('FINAL maximal-space whole metric gate',flush=True);break
            level+=1;nex=ob.Model(*LEVELS[level])
            prev,cur=ob.resize(m,prev,nex),ob.resize(m,cur,nex)
            m=nex;r=ob.Residual(m)
            continue
        if abs(arc_error)>.04*step:
            step*=.55
            if step<.0006:break
            continue
        accepted+=1;prev,cur=cur,x
        if held['focal_product']>=10:
            print('FINAL actual sampled focal-diameter crossing',flush=True);break
        if row['equator_opposite_chord_lower']>.3*row['diameter_lower']:
            print('FINAL positive sampled marked/diameter threshold',flush=True);break
        step=min(.040,step*1.12)
    print('OBLATE_REFINEMENT_DONE',accepted,level,flush=True)


if __name__=='__main__':main()
