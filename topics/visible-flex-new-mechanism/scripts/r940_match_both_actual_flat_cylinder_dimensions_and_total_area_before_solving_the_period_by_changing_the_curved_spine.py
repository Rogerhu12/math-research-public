"""Vary turn radius on the exact fixed-cylinder and fixed-area fiber; solve the actual marked period."""
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
import sleeves as S

D=S.D
L=S.L
BASE_B=2.148
SIDE0=.36
ELL=.03
MESH=(48,128)
GX,GW=leggauss(32)
GX=(GX+1)/2;GW=GW/2


def configure(B,side):
    S.B=B;S.SIDE=side;D.f.SIDE=side


class BaseArea:
    def __init__(self,beta,angle_count=512):
        self.beta=beta;self.q=np.sin(beta)
        th=2*np.pi*np.arange(angle_count)/angle_count
        self.c=np.cos(th);self.s=np.sin(th)
        self.w=D.RHO-S.R+D.AMP*self.c**768
        self.P=float(self.weight([1.])[0])

    def weight(self,n):
        n=np.asarray(n)[:,None]
        h=1-2*self.q*n*self.s*self.c-(1-n*n)*self.q**2*self.c**2
        return 2*np.pi*(S.R+np.mean(self.w*np.sqrt(h),axis=1))

    def side(self,side):
        # p and side*dv use the original true raised ripple, not a derivative of a fitted spline.
        u=GX
        p=6*np.pi*D.f.EPS*np.sin(np.pi*u)**5*np.cos(np.pi*u)
        V=np.hypot(side,p)
        return GW@(V*self.weight(-p/V))

    def bend(self,B):
        configure(B,SIDE0)
        sp=S.Spine(0.)
        area=0.
        for start,kind,width,theta,_ in sp.segments:
            _,a,_,_=sp.segment(kind,width,theta,GX*width)
            area+=width*(GW@self.weight(np.sin(a)))
        return area


def geometric_bounds(radius,side,beta,scale):
    # Re-evaluate the far chord and the short reference arc bounds for THIS spine.
    ep=D.f.EPS;d=.4;slope=4*np.pi*ep/side
    ell=2*radius*np.arcsin((d+2*ep)/(2*radius))*np.sqrt(1+slope*slope)
    maxk=max(1/radius,6*ep*(np.pi/side)**2)
    ratio=ell/(2/maxk*np.sin(ell*maxk/2))
    correction=2*slope*(1+2*ep/d)/d+4*ep/d**2
    inner=1/max((1+2*ep/d)**2/radius+correction,maxk*ratio**2)
    outer=1/max(correction,4*ep*(np.pi/side)**2*ratio**2)
    horizontal=D.RHO+D.AMP/769
    vertical=D.RHO+D.AMP*D.f.integ(np.pi/2,769)
    core=(min(inner,outer)-(horizontal-S.R))*np.cos(beta)**2
    front=radius+side/2-.0004
    opposite=2*scale*(S.R+np.hypot(front+(vertical-S.R)*np.sin(beta),(vertical-S.R)*np.cos(beta)))
    return dict(spine_inner=inner,spine_outer=outer,core_exterior_lower=core,
                core_two_radius_margin=core-2*S.R,opposite_diameter_lower=opposite,
                mark_half_difference_lower=vertical-scale*horizontal)


def main():
    start=time.monotonic()
    out=Path('result');out.mkdir(exist_ok=True)
    area0=BaseArea(0.);A0=2*(area0.side(SIDE0)+area0.bend(BASE_B))
    configure(BASE_B,SIDE0)
    target=S.energy(*MESH,0.,ELL)
    rows=[];saved={};last=BASE_B;states=[]
    for j,t in enumerate(np.linspace(0,1,9)):
        beta=S.BETA*t
        a=BaseArea(beta);P=a.P;b=L/P;ell=ELL/b
        target_area=A0/b**2
        cache={}
        def evaluation(radius):
            key=float(radius)
            if key not in cache:
                half=target_area/2-a.bend(radius)
                fn=lambda side:a.side(side)-half
                sides=(.16,.57)
                if fn(sides[0])*fn(sides[1])>=0:raise ValueError(('area fiber out of bracket',t,radius,half))
                side=brentq(fn,*sides,xtol=2e-14)
                configure(radius,side)
                R=S.energy(*MESH,beta,ell)
                cache[key]=(side,R,2*(a.side(side)+a.bend(radius))-target_area)
            return cache[key]
        trial=sorted(set([BASE_B-.05,BASE_B-.025,BASE_B,BASE_B+.025,BASE_B+.05,last]))
        tested=[(r,*evaluation(r)) for r in trial]
        roots=[]
        for (r1,s1,m1,_),(r2,s2,m2,_) in zip(tested[:-1],tested[1:]):
            if abs(m1-target)<5e-10:roots.append(r1)
            elif (m1-target)*(m2-target)<0:
                roots.append(brentq(lambda r:evaluation(r)[1]-target,r1,r2,xtol=2e-9))
        if abs(tested[-1][2]-target)<5e-10:roots.append(tested[-1][0])
        rec=dict(t=t,beta=beta,target_modulus=target,scale=b,raw_sleeve=ell,
                 target_area=target_area,base_area0=A0,scaled_circumference=b*P,scaled_width=b*ell,
                 initial_fiber_scan=tested,roots=roots)
        if roots:
            rr=min(roots,key=lambda r:abs(r-last));last=rr
            ss,res,ae=evaluation(rr);configure(rr,ss)
            sp,z,c=S.energy(*MESH,beta,ell,True)
            check=BaseArea(beta,1024)
            check_area=2*(check.side(ss)+check.bend(rr))
            rec.update(radius=rr,side=ss,resistance=res,geometry=geometric_bounds(rr,ss,beta,b),normalized_base_area_error=ae,
                       independent_angle_area_error=check_area-target_area,chart_jmin=c.det_min,
                       H=z['H'],real_integrated_area=z['area'],fe_area_residual=z['area']-(target_area+2*P*ell))
            states.append((sp,z,c))
            saved[f'potential_{j}']=c.pot;saved[f'v_nodes_{j}']=c.M.x;saved[f'u_nodes_{j}']=c.M.y
        rows.append(rec)
        (out/'true-area-and-flat-components-modulus-root-search.json').write_text(json.dumps(rows,indent=2)+'\n')
        print('TRUE_FIXED_FLAT_AREA_MODULUS',json.dumps(rec),flush=True)
    if len(states)==len(rows):
        hs=[dict(target=target) for _ in rows]
        S.fourier_conditions(states,hs,laplace_lower=.005)
        sp0,z0,c0=states[0];sp1,z1,c1=states[-1]
        marks,move,end=S.end_translations(sp0,c0,sp1,c1)
        labels=np.stack(np.meshgrid((np.arange(37)+.319)/37,(np.arange(113)+.217)/113,indexing='ij'),axis=-1).reshape(-1,2)
        labels=np.vstack([labels,marks]);saved['canonical_materials']=labels;saved['endpoint_translation']=move
        for j,((sp,z,c),row,hm) in enumerate(zip(states,rows,hs)):
            t=row['t'];b=row['scale'];sp.activate()
            uv,X,N,G,II,T=c.inverse(labels+t*move)
            W,_=D.raw(uv[:,0]*sp.V,2*np.pi*uv[:,1],0.,row['beta'])
            W*=b;X*=b;G*=b*b;II*=b;T*=b
            if j==0:G0=G.copy();X0=X.copy()
            C=np.linalg.inv(np.linalg.cholesky(G0));ev=np.linalg.eigvalsh(C@G@C.swapaxes(-1,-2))
            row.update(spectrum=[float(ev.min()),float(ev.max())],fourier=hm,endpoint_choice=end,
                       actual_two_mark_half_change=abs(np.linalg.norm(X[-1]-X[-2])-np.linalg.norm(X0[-1]-X0[-2]))/2)
            for key,val in dict(native_six=W,X=X,N=N,G=G,II=II,raw=uv,canonical_tangents=T).items():saved[f'{key}_{j}']=val
        (out/'true-area-and-flat-components-modulus-root-search.json').write_text(json.dumps(rows,indent=2)+'\n')
    np.savez_compressed(out/'actual-harmonic-maps-on-the-fixed-flat-area-fiber.npz',**saved)
    print('CLOSING_FIBER',sum(bool(r['roots']) for r in rows),'OF',len(rows),'SECONDS',time.monotonic()-start,flush=True)


if __name__=='__main__':main()
