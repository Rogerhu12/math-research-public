"""Use a different physical waist with more strong-side curvature room and register the complete shoulder."""
from pathlib import Path
from math import comb
import hashlib
import json
import sys
import numpy as np
from numpy.polynomial import Polynomial
from scipy.special import betainc,beta
import r940_carry_seat_preserving_curvature_changes_through_a_fixed_width_saddle_before_pricing_the_actual_final_phase as band
from r940_match_two_incoming_characteristic_phases_to_the_same_full_width_terminal_curvature_wave import all_supports,pole_scan

TAU=2*np.pi
Q=TAU/4
CO=np.array([(-1)**k*comb(8,k)/((k+9)*beta(9,9)) for k in range(9)])
STEP=Polynomial(np.r_[np.zeros(9),CO])
LOCAL=Polynomial([0,0,0,1])*Polynomial([1,0,-1])**12

def stepjet(t):
    s=np.clip(t,0,1)
    flip=s>.5
    a=np.minimum(s,1-s)
    out=[]
    for j in range(4):
        y=STEP.deriv(j)(a)
        if j==0:y=np.where(flip,1-y,y)
        else:y=np.where((t>0)&(t<1),np.where(flip,(-1)**(j+1)*y,y),0.)
        out.append(y)
    return np.array(out)

def rising_integrals(v,wsize):
    lo=Q-wsize;hi=Q-.205
    g,wt=np.polynomial.legendre.leggauss(24)
    dx=np.clip(v-lo,0,hi-lo)
    ff=np.zeros((3,len(v)))
    for xx,ww in zip(g,wt):
        z=lo+(1+xx)*dx/2
        f=betainc(9,9,(z-lo)/(hi-lo))*ww*dx/2
        ff+=np.stack([f*np.sin(z),f*np.cos(z),f])
    w=np.maximum(v,hi)
    ff[0]+=np.cos(hi)-np.cos(w)
    ff[1]+=np.sin(w)-np.sin(hi)
    ff[2]+=w-hi
    return ff

class Physical:
    def __init__(self,rs,wsize,fraction):
        self.rs=rs
        self.wsize=wsize
        self.fraction=fraction
    def __call__(self,n,nu,par,cfg):
        alpha=TAU*np.arange(n)/n
        q=np.arange(n)*4//n
        si=np.sin(alpha);co=np.cos(alpha)
        v=np.arctan2(abs(si),abs(co));sign=np.where(q%2==0,1.,-1.)
        I,J,L=rising_integrals(np.array([Q]),self.wsize)[:,0]
        M=.8845/(I-J)
        a=self.rs+M*I;b=self.rs+M*J
        p4=self.rs*Q+M*L
        I,J,L=rising_integrals(v,self.wsize)
        f=betainc(9,9,np.clip((v-Q+self.wsize)/(self.wsize-.205),0,1))
        rho=self.rs+M*f
        arc=self.rs*v+M*L
        arc=np.where(q%2==0,q*p4+arc,(q+1)*p4-arc)
        T=np.c_[-si,co,0*si];N=np.c_[co,si,0*si];V=T*0;V[:,2]=1
        X=np.c_[np.sign(co)*(a-self.rs*(1-np.cos(v))-M*I),np.sign(si)*(self.rs*np.sin(v)+M*J),0*v]
        mks=np.arange(4)*n//4
        X0=X[mks].copy();arc0=arc[mks].copy()
        # A smooth phase change in each separate free quadrant leaves all four marks fixed.
        lo=.025;hi=Q-self.wsize-.008;blend=.10
        g1=stepjet((v-lo)/blend);g2=stepjet((hi-v)/blend)
        C=np.zeros((4,n))
        for j in range(4):
            C[j]=sum(comb(j,k)*g1[k]*g2[j-k]*(-1)**(j-k) for k in range(j+1))*(sign/blend)**j
        A=self.fraction*(self.rs-cfg['r'])
        phase=np.array(cfg['quadrant_phases'])[q]
        coeff=[]
        for j in range(4):
            coeff.append(A*sum(comb(j,k)*C[k]*float(nu)**(j-k-3)*np.sin(nu*alpha+phase+(j-k)*np.pi/2) for k in range(j+1)))
        # The opposite weak arc is changed, including its central curvature, with zero first two primitive jets at that mark.
        width=.18;tt=(alpha-3*Q)/width;ok=abs(tt)<1
        grid=np.linspace(-1,1,4097)
        scale=.18*(self.rs+M)/np.max(abs(LOCAL.deriv(3)(grid)/width**3+LOCAL.deriv(1)(grid)/width))
        for j in range(4):coeff[j][ok]+=scale*LOCAL.deriv(j)(tt[ok])/width**j
        G,F,Fp,Fpp=coeff
        X+=F[:,None]*N+Fp[:,None]*T;arc+=G+Fp;rho+=F+Fpp
        protected=abs(alpha-Q)<=.205
        meta=dict(minrho=float(rho.min()),maxrho=float(rho.max()),major_radius=float(a),minor_radius=float(b),
                  Rstrong=self.rs,Rweak=float(self.rs+M),seat_length=float(.41*(self.rs+M)),sweep_length=float(p4),
                  four_mark_delta=float(max(np.max(abs(X[mks]-X0)),np.max(abs(arc[mks]-arc0)))),
                  protected=float(np.max(abs(np.array(coeff)[:,protected]))),strong_wave_amplitude=A)
        return rho,X,T,V,N,arc,4*p4,meta

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    rows=[];best=None
    for rs,wsize,frac,nu in cfg['trials']:
        source=Physical(rs,wsize,frac)
        n=2**int(np.ceil(np.log2(max(2048,nu*cfg['points_per_wave']))))
        rr,states=band.run(n,nu,None,cfg,seed_builder=source)
        for row,st in zip(rr,states):
            scale=st['period']/TAU
            sup,_=all_supports(st['state'],st['J']*scale,st['Jp']*scale,cfg['r'],cfg['H'])
            row['support']=sup;row['trial']=[rs,wsize,frac,nu];rows.append(row)
            pl=row['peak'];score=20*max(0,pl[0]-.99)+12*max(0,pl[1]-2.94)+18*max(0,-pl[3])+max(0,-sup['least_ball_S'])+max(0,-sup['worst_ball'])
            key=(score,-min(sup['least_ball_S'],sup['worst_ball']))
            if best is None or key<best[0]:best=(key,row)
    if best is None:raise ValueError('no full physical band')
    _,chosen=best
    rs,wsize,frac,nu=chosen['trial']
    source=Physical(rs,wsize,frac)
    n=2**int(np.ceil(np.log2(max(8192,nu*cfg['independent_points_per_wave']))))
    rr,states=band.run(n,nu,None,cfg,[chosen['phase']],seed_builder=source)
    row=rr[0];st=states[0];sc=st['period']/TAU
    sup,xyz=all_supports(st['state'],st['J']*sc,st['Jp']*sc,cfg['r'],cfg['H'])
    poles=pole_scan(xyz,cfg['r'],cfg['H'],[.45,.65,.85,1.05,1.25,1.4])
    ff=out/'whole-oscillating-strong-arc-and-the-actual-one-seat-polar-boundary.npz'
    np.savez_compressed(ff,**st,waist_definition=json.dumps(dict(rs=rs,wsize=wsize,fraction=frac,quadrant_phases=cfg['quadrant_phases'])))
    sha=hashlib.sha256(ff.read_bytes()).hexdigest()
    (out/'all-strong-side-radii-and-finite-width-phases.json').write_text(json.dumps(dict(rows=rows,chosen=chosen,fine=row,support=sup,poles=poles,member=sha)))
    print(json.dumps(dict(summary=[[x['trial'],x['phase'],x['support']['worst_ball'],x['peak'][0],x['peak'][1]] for x in rows],
                 fine=row,support=sup,poles=poles,member=sha)),flush=True)
if __name__=='__main__':main()
