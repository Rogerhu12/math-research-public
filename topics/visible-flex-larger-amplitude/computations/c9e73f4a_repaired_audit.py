"""Independently audit the repaired world on both frozen surveys and the original nonzero material carrier."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from c9e73f4a_transport_parent import reopen
from c9e73f4a_transport_solve import STATE,FROZEN,MATERIAL,Companion,phases,fg
from c9e73f4a_true_core_joint import check,Shoulder,survey,emit
from c9e73f4a_knot_repair import PARENT
REPAIRED='7e1a20f8742f45c6d6c69ab9486a6ae104bcd2c71393f8eb96f82f951d286904'
CARRIER='14845cc8b23487bfa6d81c200343b61fd450377dca737b59e6fd8939ea0652d7'
META='3f64e99b4daeb7a21111dbb6e5ee0817c8f65648a9ee190d9790925d33fb0727'
class WorldBank(fg.Bank):
    """Evaluate the same six fields without materializing any unused shape Jacobians."""
    def __init__(self,g,ch,t,u):
        from c9e73f4a_shape_integrals import radial
        self.ch,self.t,self.u=ch,t,u
        self.vB,self.qB=ch.basis(t,u);T,U=np.meshgrid(t,u,indexing='ij')
        x,s,v=[g.base.at(t,u,*p) for p in ((0,0),(1,0),(0,1))]
        f,ft,fu=[radial(g,t,u,*p) for p in ((0,0),(1,0),(0,1))]
        X,S,V=x*f,s*f+x*ft,v*f+x*fu
        self.I=np.stack([(S*S).sum(0).ravel(),(S*V).sum(0).ravel(),(V*V).sum(0).ravel()])
        w,d,_=fg.cut(t,ch.edge,.17);w,d=w[:,None],d[:,None]
        self.rW,_,arc,rate,_,_=ch.arc_data(g,u,False);b=arc[:,0][None,:]-U
        self.base=np.array([T+w*(X[0]/ch.L-T),1+d*(X[0]/ch.L-T)+w*(S[0]/ch.L-1),w*V[0]/ch.L,
            U+w*b,d*b,1+w*(rate[:,0][None,:]-1)]).reshape(6,-1)+ch.guide.fields(t,u)
        p=ch.transport.anchor
        df,ds,du=[(z-radial(p,t,u,*h)).ravel() for z,h in zip((f,ft,fu),((0,0),(1,0),(0,1)))]
        for i,(a,b,e) in enumerate(np.asarray(ch.transport.fields(t,u)).reshape(2,3,-1)):
            j=3*i;self.base[j]+=a*df;self.base[j+1]+=b*df+a*ds;self.base[j+2]+=e*df+a*du

def light_survey(g,ch,c,shift):
    from c9e73f4a_knot_joint import score
    a,u1=fg.grid(g,ch,42,1);b,u2=fg.grid(g,ch,56,3);v=ch.guide.t
    layers=np.unique(np.r_[0.,*[np.linspace(0,x,13) for x in (.0035,.006,.045,.18)]])
    q=.37 if shift else .5;t=np.unique(np.r_[a,b,v,v[:-1]+q*np.diff(v),layers,1-layers])
    u=np.unique(np.r_[u1,u2,np.linspace(0,np.pi/2,80),(np.arange(79)+q)*np.pi/2/79])
    peak=energy=0.;where=None;mins={key:np.inf for key in ('v_t_min','angle_u_min','det_min','A_min','R_min')}
    for i in range(0,len(t),2):
        tt=t[i:i+2];bank=WorldBank(g,ch,tt,u);r,m,_,_=bank.evaluate(c)
        e,av=score(r);j,k=np.unravel_index(e.argmax(),(len(tt),len(u)));energy+=av.sum()
        if e.max()>peak:peak=e.max();where=(tt[j],u[k])
        for key in mins:mins[key]=min(mins[key],m[key])
    return dict(peak=peak,rms=np.sqrt(energy/(len(t)*len(u))),worst_native=where,radial=len(t),angular=len(u),**mins)

def main():
    a=argparse.ArgumentParser(description=__doc__)
    for key in ('source','warm','collar','parent','repair','anchor','frozen','guide','harmonic','carrier','metadata'):
        a.add_argument(key,type=Path)
    z=a.parse_args();base=json.loads(check(z.parent,PARENT));repaired=json.loads(check(z.repair,REPAIRED))
    if set(base)!=set(repaired) or any(v!=repaired[k] for k,v in base.items() if k!='shape'):
        raise ArithmeticError('change outside the physical controls')
    anchor=json.loads(check(z.anchor,STATE));fix=json.loads(check(z.frozen,FROZEN));d=json.loads(check(z.carrier,CARRIER));m=json.loads(check(z.metadata,META))
    if (d['anchor'],d['frozen'],d['original_guide'],d['mix'])!=(STATE,FROZEN,MATERIAL,1.) or m['material_transport_sha256']!=CARRIER:
        raise ValueError('different original carrier')
    g,ch,c,_,_,bound=reopen(z.source,z.warm,z.collar,z.repair,REPAIRED,z.guide,z.harmonic)
    n=ch.nv+ch.nq
    if fix['coordinates_and_fixed_metric'][-len(c[n:]):]!=c[n:].tolist():raise ValueError('different frozen profile')
    old=Shoulder(g.base,anchor['shape_modes'],np.unique(anchor['shape_knots']),anchor['shape'])
    ch.transport=Companion(old,d['t'],d['coefficients']);ch.transport_mix=1.
    t=ch.guide.t;ch.guide.t=np.unique(np.r_[t,t[:-1]+.5*np.diff(t)])
    tt=np.array([0.,g.base.w,.09620454545454546,.2536,.765,1.]);uu=np.linspace(0,np.pi/2,11)
    native=fg.Bank(g,ch,tt,uu);fast=WorldBank(g,ch,tt,uu)
    gap=max(np.max(abs(x-y)) for x,y in zip(native.fields(c),fast.fields(c)))
    rgap=np.max(abs(native.evaluate(c)[0]-fast.evaluate(c)[0]))
    if max(gap,rgap)>2e-12:raise ArithmeticError('two physical evaluators disagree')
    raw=light_survey(g,ch,c,False);shift=light_survey(g,ch,c,True)
    emit('repaired_fixed_parameter_world',state=REPAIRED,parent=PARENT,anchor=STATE,reference=FROZEN,
         carrier=CARRIER,fast_field_agreement=gap,fast_Gram_agreement=rgap,Gram=raw,shifted=shift,phases=phases(g,ch,c,24),reference_curvature=bound)
if __name__=='__main__':main()
