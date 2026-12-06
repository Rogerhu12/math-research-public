"""Change only the external convex cylinder of the d=.18 closed stadium reference.
The new degree of freedom changes the actual cap position, metric and material
width. All angular formulas are in the original arclength labels.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
import side
import belt
from rounding import J,dot
from signed import q,sin_hi,cos_lo,cos_hi

A0=1+22*np.prod(np.arange(2,65,2)/np.arange(3,66,2))
B=3.72;R=.996;EPS=1e-5;DEL=.12;BASE=1.34
G=np.array([np.cos(DEL),0,np.sin(DEL)])
K=np.array([-np.sin(DEL),0,np.cos(DEL)])
EY=np.array([0.,1.,0.])
AX=np.stack([G,EY,K])

def check():
    e=q(.00001);d=q(.12);B=q(3.72);R=q(.996);end=q(1.34);b=1+F(22,65);A=F(1)
    for i in range(3,66,2):A*=F(i-1,i)
    A=1+22*A
    # Wing support h''+h=rho with h(0)=b,h'(0)=0.  For 0<=t<=d,
    # cos(t)^64<=(1-32t²+507t⁴) by the second upper binomial bound.
    h=b*cos_hi(d)+23*d*d/2-704*d**4/12+11154*d**6/30
    D=q(9.49559);assert 4*(B**2+(h-R)**2)<(D-2*R)**2
    assert 2*(B+R)<D and D/10<q(.95)
    assert (A-R)**2+end**2<B**2*(1-e)
    hard=q(.95)*(A-b);assert hard>3*D/10
    # At the terminal high z foot on the cap, a sqrt(q0) dilation lies in the
    # smooth convex core. The cap support in that direction adds R.
    foot=q(.05)*b+q(.95)*A-R;q0=1-e
    D1=q(11.84)
    assert 4*q0*(B**2+(foot*cos_lo(d))**2)>(D1-2*R)**2
    weak=b-R
    slope2=(B+R)**2/B**2*d*d/(1-(weak*d/B)**2)+1
    weakroof=q(.695);assert 4*weak**2*slope2<weakroof**2
    tv=(A-R+b-R)*e+(B*B+(A-R)**2)*e/q(2.2)
    # Only these two weak labels are used; O·V>=0 at both.
    quarter=R*(F(355,113)/2+tv/(B*(1-e)))+tv
    assert 2*quarter+weakroof<q(3.827)
    # Preserve all exact numbers needed to compare the root's unchanged return.
    return {k:[str(x),float(x)] for k,x in locals().items() if isinstance(x,F)}

class Cap:
    def __init__(self,phase,n):
        s,theta,rho,X,H,V,E=belt.input_circle(phase,n)
        self.s=s;self.N=-E;self.theta=theta
        rs=22*64*(-(1-phase)*np.cos(theta)**63*np.sin(theta)+phase*np.sin(theta)**63*np.cos(theta))/rho
        O=-E;xi=X-R*O;self.raw=xi
        self.core=[];self.norm=[]
        for d in (G,K):
            self.core.append(J(xi@d,(1-R/rho)*(H@d),0,R*rs/rho**2*(H@d)+(1-R/rho)*(E@d)/rho))
            self.norm.append(J(O@d,(H@d)/rho,0,(E@d)/rho**2-(H@d)*rs/rho**2))
        self.supp=dot(self.core,self.norm)
    def world(self,F):
        return np.stack([np.stack([a.z[j] for a in F],axis=-1)@AX for j in range(6)],axis=1)
    def width(self):
        x=self.core[0];return (B**2*(1-EPS)-x*x)**.5-BASE
    def round(self,t):
        u=J(t,0,1);t2=u*u;t4=t2*t2;t5=t4*u;t6=t5*u;t7=t6*u;t8=t7*u
        wb=(35/32)*(2*t4-(12/5)*t5+t6-t7/7);iw=(35/32)*((2/5)*t5-(2/5)*t6+t7/7-t8/56)
        fa=1-EPS*iw;fb=fa-EPS*(1-u)
        x,z=[b*fa**.5 for b in self.core];y=(B**2*fb-x*x)**.5
        wa=(1-wb)*fa**.5/self.supp
        raw=[wa*self.norm[0]+wb*x/B**2,wb*y/B**2,wa*self.norm[1]]
        den=dot(raw,raw)**-.5
        return self.world([b+R*nn*den for b,nn in zip((x,y,z),raw)])
    def roof(self,t):
        u=J(t,0,1);x,z=[b*((1-EPS)**.5*u) for b in self.core]
        y=(B**2-x*x)**.5
        return self.world([x*(1+R/B),y*(1+R/B),z])
    def vertical(self,t):
        wid=self.width();yt=BASE+J(t,0,1)*wid
        return self.world([self.core[0]+R*self.norm[0],yt,self.core[1]+R*self.norm[1]])
def summary(Js,normal_sign):
    d1,d2=Js[:,:,1],Js[:,:,2]
    C=np.cross(d1,d2);area=np.linalg.norm(C,axis=-1)
    if np.min(area)<1e-14:raise ValueError('sampled chart rank')
    N=normal_sign*C/area[...,None]
    h=np.stack([np.einsum('...i,...i->...',Js[:,:,i],N) for i in (3,4,5)],axis=2)
    g=np.stack([np.sum(d1*d1,axis=-1),np.sum(d1*d2,axis=-1),np.sum(d2*d2,axis=-1)],axis=2)
    m=(h[:,:,0]*g[:,:,2]+h[:,:,2]*g[:,:,0]-2*h[:,:,1]*g[:,:,1])/(2*area**2)
    k=(h[:,:,0]*h[:,:,2]-h[:,:,1]**2)/area**2
    bound=abs(m)+np.sqrt(np.maximum(0,m*m-k))
    return N,g,dict(min_area=float(np.min(area)),max_principal_abs=float(np.max(bound)))
def main():
    out=Path('out');out.mkdir(exist_ok=True);proof=check()
    (out/'exact-rotated-cap-budgets.json').write_text(json.dumps(proof,indent=2))
    record=[];old=None
    for j,phase in enumerate((0.,.25,.5,.75,.95)):
        c=Cap(phase,1024);W=c.width();v=np.linspace(0,1,17);t=np.unique(np.r_[np.linspace(0,2,81),[.0001,.005,.025,1.975,1.995,1.9999]])
        u=np.linspace(1,.002,39)
        faces=[np.asarray([c.vertical(vv) for vv in v]),np.asarray([c.round(tt) for tt in t]),np.asarray([c.roof(uu) for uu in u])]
        values={};diags={}
        for name,F,sign in zip(('side','round','roof'),faces,(-1,-1,1)):
            N,g,z=summary(F,sign);values[name+'_jets']=F;values[name+'_outward']=N;values[name+'_gram']=g
            diags[name]=z
        if j==0:old=values
        seam=np.linalg.norm(faces[0][-1,:,0]-faces[1][0,:,0],axis=1)
        next_seam=np.linalg.norm(faces[1][-1,:,0]-faces[2][0,:,0],axis=1)
        if max(max(seam),max(next_seam))>1e-10:raise ValueError('edge labels')
        if min(np.einsum('ni,ni->n',values['side_outward'][0],c.N))<.999999:raise ValueError('side orientation')
        if min(np.einsum('ni,ni->n',values['side_outward'][-1],values['round_outward'][0]))<.999999:raise ValueError('round orientation')
        if min(np.einsum('ni,ni->n',values['round_outward'][-1],values['roof_outward'][0]))<.999999:raise ValueError('roof orientation')
        width=W.z[0];negative_index=(-np.arange(len(width)))%len(width)
        width_shift=float(max(abs(width-width[negative_index])))
        result=dict(phase=phase,real_mirror_width_difference=width_shift,minimum_width=float(min(width)),
            maximum_width=float(max(width)),side_round_seam=float(max(seam)),roof_round_seam=float(max(next_seam)),faces=diags)
        if phase==0 and width_shift<.01:raise ValueError('material edge did not change')
        np.savez_compressed(out/f'tilted-cap-{j}.npz',s=c.s,v=v,t=t,u=u,width=width,width_s=W.z[1],
                width_ss=W.z[3],axis=G,pole=np.array([0,B+R,0]),**values)
        print('TILTED_CAP',json.dumps(result),flush=True);record.append(result)
    (out/'five-geometric-cap-frames.json').write_text(json.dumps(record,indent=2))
if __name__=='__main__':main()
