"""Change the physical initial curvature so the two tip evolutes and the desired pole share one axis."""
from pathlib import Path
from math import comb
import hashlib
import json
import sys
import numpy as np
from scipy.special import betainc
from r940_open_a_periodic_curvature_channel_on_the_strong_side_of_a_single_swept_seat_before_positive_cap_matching import Q, TAU, LOCAL, stepjet, band, all_supports

def rising(v,lo,hi):
    nodes,weights=np.polynomial.legendre.leggauss(24)
    dx=np.clip(v-lo,0,hi-lo)
    val=np.zeros((3,len(v)))
    for node,weight in zip(nodes,weights):
        z=lo+(1+node)*dx/2
        f=betainc(9,9,np.clip((z-lo)/(hi-lo),0,1))*weight*dx/2
        val+=np.stack((f*np.sin(z),f*np.cos(z),f))
    z=np.maximum(v,hi)
    val+=np.stack((np.cos(hi)-np.cos(z),np.sin(z)-np.sin(hi),z-hi))
    return val

def plain(v):
    return np.stack((1-np.cos(v),np.sin(v),v))

def up_jet(x,lo,width,sign):
    return stepjet((x-lo)/width)*(np.asarray(sign)/width)**np.arange(4)[:,None]

def complement(jet):
    f=-jet.copy()
    f[0]+=1
    return f

def prod(a,b):
    return np.array([sum(comb(j,k)*a[k]*b[j-k] for k in range(j+1)) for j in range(4)])

def trigjets(x):
    # sin(2x)^4 times a chiral trigonometric polynomial
    d=np.arange(4)[:,None]
    si=(3*(d==0)-4*4**d*np.cos(4*x+d*np.pi/2)+8**d*np.cos(8*x+d*np.pi/2))/8
    ch=3**d*np.cos(3*x+d*np.pi/2)+.4*5**d*np.sin(5*x+d*np.pi/2)
    return prod(si,ch)

class Source:
    def __init__(self,strong,weak,B,ratio):
        self.width=strong,weak
        self.B=B
        self.ratio=ratio
    def __call__(self,n,nu,par,cfg):
        alpha=TAU*np.arange(n)/n
        si=np.sin(alpha);co=np.cos(alpha)
        q=4*np.arange(n)//n;sg=np.where(q%2==0,1.,-1.)
        v=np.arctan2(abs(si),abs(co));s,w=self.width
        def integ(z):
            return plain(z)-rising(z,s,s+.018),rising(z,Q-w-.014,Q-w)
        S,W=integ(np.array([Q]));S=S[:,0];W=W[:,0]
        rb=.315
        x=.8845/(1-S[1]-(1-S[0])*W[1]/W[0]);y=x*(1-S[0])/W[0]
        a=rb+x;b=a-.8845;p4=rb*Q+x*S[2]+y*W[2]
        S,W=integ(v)
        fs=complement(up_jet(v,s,.018,sg));fw=up_jet(v,Q-w-.014,.014,sg)
        rho=rb+x*fs[0]+y*fw[0]
        arc=rb*v+x*S[2]+y*W[2]
        arc=np.where(q%2==0,q*p4+arc,(q+1)*p4-arc)
        X=np.c_[np.sign(co)*(a-rb*(1-np.cos(v))-x*S[0]-y*W[0]),np.sign(si)*(rb*np.sin(v)+x*S[1]+y*W[1]),0*v]
        T=np.c_[-si,co,0*v];N=np.c_[co,si,0*v];V=T*0;V[:,2]=1
        ids=np.arange(4)*n//4;old=X[ids].copy();old_arc=arc[ids].copy()
        coeff=np.zeros((4,n));d=np.arange(4)[:,None]
        for ctr,A in [(0.,self.B),(np.pi,self.B*self.ratio)]:
            t=(alpha-ctr+np.pi)%TAU-np.pi
            fast=complement(up_jet(abs(t),s-.018,.018,np.sign(t)))
            correction=complement(up_jet(abs(t),s+.025,.14,np.sign(t)))
            line=np.stack((t,np.ones(n),0*t,0*t))
            coeff+=A*(prod(fast,nu**(d.astype(float)-3)*np.sin(nu*t+d*np.pi/2))-prod(correction,line)/nu**2)
        width=.75*w;tt=(alpha-3*Q)/width;ok=abs(tt)<1
        grid=np.linspace(-1,1,4097)
        scale=.08*(rb+y)/np.max(abs(LOCAL.deriv(3)(grid)/width**3+LOCAL.deriv(1)(grid)/width))
        for j in range(4):
            coeff[j,ok]+=scale*LOCAL.deriv(j)(tt[ok])/width**j
        mask=complement(fw);mask[:,si<0]=np.array([[1.],[0.],[0.],[0.]])
        coeff+=2.e-9*prod(prod(complement(fs),mask),trigjets(alpha))
        G,F,Fp,Fpp=coeff;arc+=G+Fp;X+=F[:,None]*N+Fp[:,None]*T;rho+=F+Fpp
        protect=abs(alpha-Q)<=w
        meta=dict(major_radius=a,minor_radius=b,tip_reference_radius=rb+x,weak_radius=rb+y,protected_arc=2*w*(rb+y),
                  sweep=p4,amplitude=self.B,minrho=float(min(rho)),maxrho=float(max(rho)),
                  four_mark_changes=float(max(np.max(abs(X[ids]-old)),np.max(abs(arc[ids]-old_arc)))),
                  curvature_jet_in_seat=float(np.max(abs(coeff[:,protect]))))
        return rho,X,T,V,N,arc,4*p4,meta

def winding(x,y):
    z=np.roll(x,-1)*y-np.roll(y,-1)*x
    return int(np.count_nonzero((y<=0)&(np.roll(y,-1)>0)&(z<0))-np.count_nonzero((y>0)&(np.roll(y,-1)<=0)&(z>0)))

def evaluate(st,rr,cfg,offsets):
    scale=st['period']/TAU
    sup,xyz=all_supports(st['state'],st['J']*scale,st['Jp']*scale,cfg['r'],cfg['H'])
    om,Y,X,N,ell,base=xyz
    best=None;axis=[]
    for xx,yy in offsets:
        for h in cfg['pole_heights']:
            P=np.array([xx,yy,h]);D=X-P;t=Y-np.cross(om,D)
            G=winding(t[:,0],t[:,1]);F=winding(om[:,2]-1,t[:,2])
            clearance=float(min(np.einsum('ij,ij->i',N,D)-cfg['r']*(1-N[:,2])))
            rad=cfg['H']-np.linalg.norm(P);area=float(base-P@ell)
            length=float(np.max(np.linalg.norm(D,axis=1)))
            horizontal=float(min(np.sum(N[:,:2]*D[:,:2],axis=1)))
            feasible=(clearance>0 and area>0 and rad>=0)
            joint=min(G/3,F/2)
            key=(int(feasible),joint,int(G>=3)+int(F>=2),min(20.,clearance*30),G+F,-abs(h-.95))
            data=dict(P=P.tolist(),G=G,F=F,min_G=float(min(np.hypot(t[:,0],t[:,1]))),min_F=float(min(np.hypot(om[:,2]-1,t[:,2]))),
                       clearance=clearance,horizontal_support=horizontal,area=area,meridian_chord_floor=length)
            if xx==0 and yy==0:axis.append(data)
            if best is None or key>best[0]:best=key,data
    return sup,best[1],axis

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    best=None;allrows=[]
    for s,w,B,ratio,nu,d,L in cfg['trials']:
        source=Source(s,w,B,ratio);local=dict(cfg,d=d,pedestal=L)
        n=2**int(np.ceil(np.log2(max(2048,nu*cfg['points_per_wave']))))
        rr,states=band.run(n,nu,None,local,seed_builder=source)
        for row,st in zip(rr,states):
            sup,pt,axis=evaluate(st,row,cfg,[[0,0]])
            pk=row['peak'];geom=min(1-pk[0],2.948-pk[1],pk[3],row['seed']['protected_arc']-row['seed']['sweep'])
            area=min(sup['worst_ball'],sup['least_ball_S'])
            score=(min(0,geom),min(0,area),min(pt['G']/3,pt['F']/2),pt['G']+pt['F'],min(2,area))
            trial=[s,w,B,ratio,nu,d,L]
            data=dict(trial=trial,phase=row['phase'],peak=pk,global_ball_margin=area,center=pt)
            allrows.append(data)
            if best is None or score>best[0]:best=score,data
        if states:del states
    if best is None:raise ValueError('no surviving full physical band')
    _,chosen=best;s,w,B,ratio,nu,d,L=chosen['trial'];n=2**int(np.ceil(np.log2(nu*cfg['independent_points_per_wave'])))
    source=Source(s,w,B,ratio)
    rr,states=band.run(n,nu,None,dict(cfg,d=d,pedestal=L),[chosen['phase']],seed_builder=source)
    if not states:raise ValueError('independent refinement did not reach its full width')
    row,st=rr[0],states[0]
    sup,pt,axis=evaluate(st,row,cfg,cfg['offsets'])
    ff=out/'actual-centered-periodic-single-seat-waist-and-full-parabolic-mouth.npz'
    np.savez_compressed(ff,**st,initial_definition=json.dumps(chosen['trial']))
    result=dict(chosen=chosen,fine=row,support=sup,pole=pt,centered_poles=axis,member=hashlib.sha256(ff.read_bytes()).hexdigest())
    (out/'all-axis-centered-physical-candidates.json').write_text(json.dumps(dict(trials=allrows,**result)))
    print(json.dumps(result),flush=True)
if __name__=='__main__':main()
