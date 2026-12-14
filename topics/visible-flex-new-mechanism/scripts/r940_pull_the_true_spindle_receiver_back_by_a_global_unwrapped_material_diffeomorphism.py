"""A full spherical material chart for every actual returning spindle cap."""
import json
from pathlib import Path
import numpy as np
from r940_register_a_whole_spindle_complement_on_its_actual_two_body_rolling_receiver import Receiver,dot,unit,norm,smooth

def twist(s,a):
    b=1.725;d=.12
    x=np.abs((s+np.pi)%(2*np.pi)-np.pi)
    k=(np.pi-(b+d/2)/a)/(np.pi-b-d/2)
    z=np.clip((x-b)/d,0,1)
    primitive=z**4*(2.5-3*z+z*z)
    val=x/a+(k-1/a)*(d*primitive+np.maximum(0,x-b-d))
    return np.sign((s+np.pi)%(2*np.pi)-np.pi)*val

def global_axis(obj,s,v):
    a=obj.a
    cut=1.03;av=np.abs(v);t=np.clip((av-cut)/(np.pi/2-cut),0,1)
    bc=np.arcsin(obj.G0)
    slope=a*np.cos(cut)/np.sqrt(1-obj.G0**2)
    # monotone quadratic joined with the actual normal angle at the two-jet seam
    tip=bc+(np.pi/2-cut)*slope*t+(np.pi/2-bc-(np.pi/2-cut)*slope)*t*t
    beta=np.copysign(np.where(av<cut,np.arcsin(np.clip(a*np.sin(av),-1,1)),tip),v)
    ss=(s+np.pi)%(2*np.pi)-np.pi
    alpha=ss+(1-smooth((av-1.06)/.36))*(twist(ss,a)-ss)
    X,_=obj.side(beta,alpha,0.)
    return unit(X)

def outside(s,v):
    c=1.383+.323*np.exp(-(v/.185)**4)
    return (np.abs(s/c)**256+np.abs(v/1.009)**256)**(1/256)-1

def geometry(obj,s,v):
    u=global_axis(obj,s,v);x,n,f=obj.surface(u)
    eps=1.e-6
    us=(global_axis(obj,s+eps,v)-global_axis(obj,s-eps,v))/(2*eps)
    uv=(global_axis(obj,s,v+eps)-global_axis(obj,s,v-eps))/(2*eps)
    denom=dot(n,u)
    dx=lambda d:norm(x)[:,None]*(d-(dot(n,d)/denom)[:,None]*u)
    xs=dx(us)/np.cos(v)[:,None];xv=dx(uv)
    return x,n,xs,xv,denom,f

def main():
    nn=224;nv=129
    s,v=np.meshgrid((np.arange(nn)+.37)*2*np.pi/nn-np.pi,
               (np.arange(nv)+.3)*np.pi/nv-np.pi/2,indexing='ij')
    take=outside(s,v)>0
    # The true negative collar is supplied in its separate Fermi coordinates.
    # Priced here are all unmodified bulk material charts and the genuine round core.
    s=s.ravel();v=v.ravel();take=take.ravel()
    rows=[]
    for j,a in enumerate(np.linspace(1,.66,5)):
        obj=Receiver(a,1.)
        X,N,S,V,positive,fil=geometry(obj,s,v)
        E=dot(S,S);F=dot(S,V);G=dot(V,V);jac=dot(N,np.cross(S,V))
        if j==0:E0=E.copy();F0=F.copy();G0=G.copy();A0=np.abs(jac)
        d0=E/E0-1;d1=(F-E*F0/E0)/A0;d2=(G-2*F*F0/E0+E*(F0/E0)**2)*E0/A0**2-1
        err=(np.abs(d0+d2)+np.hypot(d0-d2,2*d1))/2
        mask=err.copy();mask[~take]=-1;i=mask.argmax()
        rows.append(dict(a=float(a),min_radial=float(positive.min()),min_oriented_area=float(jac.min()),
            hard_error=float(err[~take].max()),bulk_error=float(err[i]),bulk_rms=float(np.sqrt(np.mean((d0*d0+2*d1*d1+d2*d2)[take]))),
            max_index=[float(s[i]),float(v[i])],fillet=fil,loop_error=obj.screen,
            area=float(np.sum(jac*np.cos(v))*2*np.pi**2/(nn*nv)),
            vol=float(np.sum(dot(X,N)*jac*np.cos(v))*2*np.pi**2/(3*nn*nv))))
        print('TRUE_FULL_SPINDLE_MATERIAL',json.dumps(rows[-1]),flush=True)
    Path('true-spindle-global-material.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':main()
