"""Close a nonplanar one-seat waist under a horizontal half-turn and develop its true negative collar."""
from pathlib import Path
import json,hashlib,sys
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.special import betainc
from r940_preserve_one_complete_swept_circle_and_all_four_marks_while_changing_the_opposite_beta_waist_with_two_sided_support_derivatives import Waists,threshold_cone,levels,solve,seven,exposure,winding_atlas,P2

def symmetric_ring(W,row):
    n=len(W.a)-1;ix=(n//2-np.arange(n+1))%n
    raw=np.einsum('i,ijn->jn',row['weights'],W.bank)
    parity=np.array([-1.,1.,-1.,1.])[:,None]
    g,f,d,dd=(raw+parity*raw[:,ix])/2
    dr=f+dd;lim=min(np.min(np.where(dr<0,(W.rho-.301)/np.maximum(1e-40,-dr),1e30)),.75/np.max(abs(dr)/W.rho))
    amp=lim*row['amplitude'];rho=W.rho+amp*dr;arc=W.ds+amp*(g+d)
    th=W.a;co=np.cos(th);si=np.sin(th)
    x=W.x+amp*(f*co-d*si);y=W.y+amp*(f*si+d*co)
    belt=abs((th-.5*np.pi+np.pi)%P2-np.pi)<=.207
    x0=np.max(abs(x[belt]))+.011
    return th,rho,arc,x,y,x0

def lifted(data,params):
    th,rho,s,xa,ya,r0=data;N=len(th);k0=1/rho;R=np.max(abs(xa))
    kgp=CubicSpline(th,np.r_[k0[:-1],k0[0]],bc_type='periodic')(th,1)/rho
    a=-np.sin(th);d=np.cos(th);dx=R-r0
    def jets(x):
        t=np.clip((abs(x)-r0)/dx,0,1);p=np.zeros_like(t);p1=p.copy();p2=p.copy()
        q=betainc(7,7,t);q1=12012*t**6*(1-t)**6;q2=72072*t**5*(1-t)**5*(1-2*t)
        for coeff,fmt,phase in params['modes']:
            z=fmt*t+phase
            p+=coeff*np.cos(z);p1-=coeff*fmt*np.sin(z);p2-=coeff*fmt**2*np.cos(z)
        return q*p,np.sign(x)*(q*p1+q1*p)/dx,(q*p2+2*q1*p1+q2*p)/dx**2
    phi,px,pxx=jets(xa);b=a*a*px;b1=-2*a*d*k0*px+a**3*pxx
    d0=params['radial'][0]
    def fields(amp):
        z=amp*b;k=np.hypot(k0,z);angle_s=amp*(k0*b1-b*kgp)/(k*k)
        m=amp*d*a*px-angle_s;return k,m
    def peak(k,m):
        n=(m*m-d0*d0)/k
        return float(np.max(.148*(abs(k+n)+np.hypot(k-n,2*m))))
    wanted=params['shear'];rough=fields(.0001)[1];amp=min(.16/max(abs(phi)),wanted/max(1e-12,np.max(abs(rough))/.0001))
    for _ in range(14):
        k,m=fields(amp)
        if peak(k,m)<.977:break
        amp*=.78
    k,m=fields(amp);phi*=amp;cf=np.cos(phi);sf=np.sin(phi)
    D=np.c_[cf,0*cf,sf];Y=np.c_[0*cf,1+0*cf,0*cf];Z=np.c_[-sf,0*cf,cf]
    T=a[:,None]*D+d[:,None]*Y;P=d[:,None]*D-a[:,None]*Y
    N=(k0[:,None]*P-amp*b[:,None]*Z)/k[:,None];V=np.cross(N,T)
    xx=np.linspace(0,R,32769);pc=amp*jets(xx)[0]
    F=cumulative_simpson(np.c_[np.cos(pc),np.sin(pc)],x=xx,axis=0,initial=0)
    spl=CubicSpline(xx,F,axis=0);pos=spl(abs(xa))*np.sign(xa[:,None])
    X=np.c_[pos[:,0],ya,pos[:,1]];state=np.c_[k,m,X,T,V,N];state[-1]=state[0]
    fun=CubicSpline(s,state,axis=0,bc_type="periodic")
    marks=fun(np.arange(4)*s[-1]/4)[:,2:5]
    wit=.5*(np.linalg.norm(marks[0]-marks[2])-np.linalg.norm(marks[1]-marks[3]))
    # R sends material angle theta to pi-theta. In arclength its fixed origin is theta=pi/2, so s maps to 2 s_N-s.
    Rm=np.array([-1,1,-1]);j=(len(th[:-1])//2-np.arange(len(th)))%(len(th)-1)
    symmetry=float(np.max(abs(X[j]-X*Rm)))
    return lambda n:(fun(np.arange(n)*s[-1]/n),s[-1]),dict(actual_max_waist_torsion=float(np.max(abs(m))),cylinder_tilt=float(np.max(abs(phi))),
         initial_focal=peak(k,m),quarter_material_witness=float(wit),halfturn_position_defect=symmetry,
         zero_tilt_x_radius=float(r0),curvature_radius_min=float(np.min(1/k)),material_witness=float(wit),
         long_chord_loss=float(max(0,R-np.linalg.norm(F[-1]))))

def price(data,p,n,full):
    ini,meta=lifted(data,p);q,z=solve(n,p['radial'],{},initializer=ini)
    if z is None:return None,None
    q.update(meta);q['parameters']=p
    q['exposure']=exposure(z,.296);q['level']=levels(z);q['auxiliary']=threshold_cone(z['k'])
    aa=winding_atlas(z['k']+1j*z['m']);q['atlas']={k:v for k,v in aa.items() if k!='intervals'}
    if full:q['pole_choices']=seven(z,q['radius'])
    return q,z

def enclose_auxiliary_thresholds(k):
    """Prove positive spanning for every field in a uniform neighborhood of this literal polygonal curvature field."""
    from fractions import Fraction
    from flint import arb,ctx
    ctx.prec=160
    n=len(k);kp=np.roll(k,-1);th=np.linspace(k.min(),k.max(),97)[1:-1]
    upper=np.maximum(k,kp);lower=np.minimum(k,kp)
    angles=P2*np.arange(n+1)/n
    integ=(np.exp(1j*angles[1:])-np.exp(1j*angles[:-1]))/1j
    def exact_floor(t,D):
        g=[Fraction.from_float(float(y)) for y in k];h=Fraction.from_float(float(t));l=len(g)
        f=[2 if min(g[i],g[(i+1)%l])>h+D else (0 if max(g[i],g[(i+1)%l])<h-D else 1) for i in range(l)]
        a=arb(0);b=arb(0);twopi=2*arb.pi();start=0
        for i in range(1,n+1):
            if i==n or f[i]!=f[start]:
                if f[start]:
                    x=twopi*start/n;y=twopi*i/n
                    a+=(y.sin()-x.sin())*f[start]/2;b+=(x.cos()-y.cos())*f[start]/2
                start=i
        ub=arb(f.count(1))*arb.pi()/n
        return a,b,ub
    for e in range(4,31):
        D=2.**(-e)
        sure=lower[None,:]>th[:,None]+D;possible=upper[None,:]>=th[:,None]-D
        gap=possible&(~sure);z=(sure+.5*gap)@integ;rad=np.pi/n*np.sum(gap,axis=1)
        det=z.real[:,None]*z.imag[None,:]-z.imag[:,None]*z.real[None,:]
        lo=det-rad[:,None]*abs(z)[None,:]-abs(z)[:,None]*rad[None,:]-rad[:,None]*rad[None,:]
        tri=np.minimum(np.minimum(lo[:,:,None],lo[None,:,:]),lo.T[:,None,:])
        a,b,c=np.unravel_index(np.argmax(tri),tri.shape)
        if tri[a,b,c]<=1.e-11:continue
        ids=[a,b,c];cols=[exact_floor(th[j],Fraction(1,2**e)) for j in ids];ds=[]
        for (a,b,x),(c,d,y) in zip(cols,cols[1:]+cols[:1]):
            ds.append(a*d-b*c-x*(c*c+d*d).sqrt()-y*(a*a+b*b).sqrt()-x*y)
        if all(s>arb(0) for s in ds):
            return dict(sup_distance_and_level_radius_each=2.**(-e-1),thresholds=[float(th[j]).hex() for j in ids],
                        directed_pair_determinants=[str(q) for q in ds])
    return dict(no_enclosure_found=True)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    prev=json.loads(str(np.load(f)['fixed_seed']));W=Waists(32768);data=symmetric_ring(W,prev)
    rng=np.random.default_rng(2972);rows=[]
    for i in range(cfg['profiles']):
        freq=[0.,rng.uniform(1.8,5.),rng.uniform(4.,9.)]
        modes=[[rng.normal(),j,rng.uniform(-2.,2.)] for j in freq]
        for shear in cfg['shears']:
            law=cfg['radial'][i%len(cfg['radial'])]
            params=dict(modes=modes,shear=shear,radial=law,waist_parent=prev)
            q,z=price(data,params,cfg['coarse'],False)
            if q:rows.append(q)
    def score(q):
        a=q['atlas'];g=q['auxiliary'];return (25*max(0,q['focal']-.99)+12*max(0,q['actual_rim_focal']-.992)
             +8*max(0,.012-q['exposure'])+10*max(0,q['observed_diameter']-q['material_witness']/.3)+.3*max(0,g['max_direction_gap']-3.05)
             +.9*max(0,q['minimum_y']+.035)+.12*a['bad_width']+3*a['largest_bad_gap']+.03*q['level']['max_reverse'])
    chosen=[]
    for fn in (score,lambda q:score(q)+q['atlas']['bad_width'],lambda q:score(q)+.3*max(0,.1+q['minimum_y'])):
        for z in sorted(rows,key=fn)[:3]:
            if z not in chosen:chosen.append(z)
    mid=[]
    for z in chosen:
        q,_=price(data,z['parameters'],cfg['middle'],False)
        if q:mid.append(q)
    best=min(mid,key=score);r,z=price(data,best['parameters'],cfg['fine'],True)
    f=out/'spatial-one-swept-seat-closed-by-an-actual-horizontal-halfturn-and-full-darboux-shoulder.npz'
    np.savez_compressed(f,**z,fixed_seed=json.dumps(r['parameters']),material_witness=r['material_witness'])
    r['member']=hashlib.sha256(f.read_bytes()).hexdigest()
    r['directed_auxiliary']=enclose_auxiliary_thresholds(z['k'])
    r['parent_directed_auxiliary']=enclose_auxiliary_thresholds(np.load(next(Path(sys.argv[3]).rglob(cfg['member'])))['k'])
    (out/'physical-cylindrical-lifts-of-one-seat-waists-and-true-collar-prices.json').write_text(json.dumps(dict(coarse=rows,middle=mid,final=r)))
    print(json.dumps(dict(coarse=len(rows),middle=len(mid),final={k:v for k,v in r.items() if k not in ('parameters','pole_choices')},poles=len(r['pole_choices']))),flush=True)
if __name__=='__main__':main()
