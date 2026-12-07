"""Price a finite-amplitude, C2-reflected complete sphere at one fixed metric.

The whole polar cap and changing-curvature belt share one coordinate field.
Pole regularity and symmetry across the geodesic central plane are imposed on
the Cartesian embedding by the basis. No curvature tensor is prescribed.
"""
from pathlib import Path
import argparse,json,tempfile
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.linalg import null_space,lstsq
from scipy.optimize import least_squares,brentq
from scipy.special import roots_legendre
import r940_compute_the_second_and_third_order_whole_cap_obstruction_at_the_mixed_curvature_sphere_mode as sphere
import r940_tune_the_initial_mixed_curvature_bridge_for_simultaneous_first_and_third_order_full_cap_matching as prof

def model(out):
    # The original scan ended near a positive cubic value at a=1.5,b=-.4.
    # Test the neighboring previously unpriced templates with the same regular
    # sixth mode and enough room for the required initial tube.
    prices=[];choice=None;best=None
    for b in [-.4,-.46,-.52,-.58]:
        prior=None
        for a in [1.54,1.69,1.84,1.99,2.14,2.29,2.44]:
            row=prof.price(a,b,256,out)
            if row is None:continue
            prices.append(row)
            if best is None or abs(row['cubic'])<abs(best['cubic']):best=row
            if prior and row['six']*prior['six']>0 and row['cubic']*prior['cubic']<0:
                def fun(v):
                    q=prof.price(v,b,448,out,guess=(row['L']+prior['L'])/2)
                    if q is None or q['six']*row['six']<=0:raise ValueError('branch disappeared')
                    return q['cubic']
                a0=brentq(fun,prior['a'],a,xtol=5.e-8)
                choice=prof.price(a0,b,1024,out,True)
                break
            prior=row
        if choice:break
    if choice is None:choice=best
    if choice is None:raise ValueError('no physical model qualified')
    (out/'chosen-complete-model.json').write_text(json.dumps(dict(chosen=choice,candidates=prices),indent=2))
    print('ACTUAL_FINITE_INITIAL_MODEL',json.dumps(choice),flush=True)
    return choice

class Field:
    def __init__(self,model,degree,sections):
        self.L=model['L'];self.T=np.pi/2+self.L;self.base=prof.builder(model['a'],model['b'])(self.L)
        self.zheight=sphere.solve(lambda s,y:[-np.sin(self.base(s)[0])],self.L,0.,[0.])
        st=np.unique(np.r_[np.linspace(0,np.pi/2,sections+1),np.linspace(np.pi/2,self.T,sections+1)])
        knots=np.r_[[0.]*6,np.sin(np.pi*st[1:-1]/(2*self.T))**2,[1.]*6]
        self.sp=BSpline(knots,np.eye(len(knots)-6),5,axis=0)
        self.blocks=[('h',1+3*k) for k in range(-degree,degree+1)]+[('v',3*k) for k in range(degree+1)]
    def product(self,s,t,full=False):
        s=np.array(s);p=np.pi/(2*self.T);v=p*s;x=np.sin(v);c=np.cos(v);xp=p*c;xpp=-p*p*x
        q=np.clip(x*x,0,1);qq=2*x*xp;qqq=2*(xp*xp+x*xpp)
        B=self.sp(q);Bs=self.sp(q,1)*qq[:,None];Bss=self.sp(q,2)*qq[:,None]**2+self.sp(q,1)*qqq[:,None]
        blocks=[[] for _ in range(6 if full else 3)]
        under=s<=np.pi/2
        al=np.empty(len(s));P=al.copy();n=al.copy();zz=al.copy()
        al[under]=s[under];P[under]=np.sin(s[under]);n[under]=1
        zz[under]=self.zheight(0)[0]+np.cos(s[under])
        if np.any(~under):
            s2=s[~under]-np.pi/2;al[~under],P[~under],n[~under]=self.base(s2);zz[~under]=self.zheight(s2)[0]
        er=np.array([np.cos(t),np.sin(t),np.zeros(len(t))]).T
        et=np.array([-np.sin(t),np.cos(t),np.zeros(len(t))]).T;ez=np.broadcast_to([0.,0.,1.],er.shape)
        def join(a,b):return np.einsum('si,tj->stji',a,b)
        for kind,h in self.blocks:
            d=abs(h);pow0=x**d
            pow1=d*x**max(0,d-1)*xp
            pow2=d*(d-1)*x**max(0,d-2)*xp*xp+d*x**max(0,d-1)*xpp
            a=B*pow0[:,None];b=Bs*pow0[:,None]+B*pow1[:,None]
            c2=Bss*pow0[:,None]+2*Bs*pow1[:,None]+B*pow2[:,None]
            cs=np.cos(h*t);si=np.sin(h*t)
            if kind=='v':
                a,b,c2=c[:,None]*a,c[:,None]*b-(p*x)[:,None]*a,c[:,None]*c2-2*(p*x)[:,None]*b-(p*p*c)[:,None]*a
                H=cs[:,None]*ez;Ht=(-h*si)[:,None]*ez
            else:
                H=np.array([cs,si,np.zeros(len(t))]).T;Ht=h*np.array([-si,cs,np.zeros(len(t))]).T
            mats=[join(a,H),join(b,H),join(a,Ht)]
            if full:mats.extend([join(c2,H),join(b,Ht),join(a,-h*h*H)])
            for group,y in zip(blocks,mats):group.append(y)
        basis=[np.concatenate(group,axis=-1) for group in blocks]
        def part(a,b):return a[:,None,None]*b[None,:,:]
        N=part(np.sin(al),er)+part(np.cos(al),ez)
        orig=[part(P,er)+part(zz,ez),part(np.cos(al),er)-part(np.sin(al),ez),part(P,et)]
        if full:orig.extend([-n[:,None,None]*N,part(np.cos(al),et),-part(P,er)])
        return orig,basis,P

def stats(base,B,P,c):
    X,S,U,SS,SU,UU=[a+b@c for a,b in zip(base,B)]
    def dot(a,b):return (a*b).sum(axis=-1)
    norm=np.cross(S,U);A=np.linalg.norm(norm,axis=-1);N=norm/A[...,None]
    E=dot(S,S);F=dot(S,U);G=dot(U,U);l=dot(SS,N);m=dot(SU,N);n=dot(UU,N)
    H=(E*n-2*F*m+G*l)/(2*A*A);K=(l*n-m*m)/(A*A)
    delta=np.sqrt(np.maximum(H*H-K,0))
    g=np.stack([E,F/P[:,None],G/P[:,None]**2],axis=-1)
    err=np.abs((g[...,0]+g[...,2])/2-1)+np.hypot((g[...,0]-g[...,2])/2,g[...,1])
    return dict(gram=float(err.max()),min_area=float((A/P[:,None]).min()),min_support=float(dot(X,N).min()),
                max_abs_k=float((abs(H)+delta).max()),max_radius=float(np.linalg.norm(X,axis=-1).max()))

def run(model,degree,sections,amplitudes,out):
    field=Field(model,degree,sections);nodes=roots_legendre(max(20,sections*6))[0]
    s=np.r_[(nodes+1)*np.pi/4,np.pi/2+(nodes+1)*field.L/2,np.pi/2,field.T]
    u=np.linspace(0,np.pi/3,2*degree+9);base,B,P=field.product(s,u)
    aj=np.pi/2;eu=np.arange(24)*2*np.pi/24
    ob,bb,_=field.product([aj],eu)
    row=-2*np.mean(bb[0][0,:,2]*np.cos(3*eu)[:,None],axis=0)
    fixed=row/(row@row);Z=null_space(row[None,:]);nb=len(row)
    A=B[1].reshape(-1,3,nb);C=(B[2]/P[:,None,None,None]).reshape(-1,3,nb)
    S=base[1].reshape(-1,3);U=(base[2]/P[:,None,None]).reshape(-1,3)
    am=A@Z;cm=C@Z
    def data(v,amp,jac):
        c=fixed*amp+Z@v;ds=S+A@c;du=U+C@c
        if jac:
            return np.vstack((2*np.einsum('ai,aij->aj',ds,am),
                np.einsum('ai,aij->aj',du,am)+np.einsum('ai,aij->aj',ds,cm),
                2*np.einsum('ai,aij->aj',du,cm)))
        return np.r_[np.einsum('ij,ij->i',ds,ds)-1,np.einsum('ij,ij->i',ds,du),np.einsum('ij,ij->i',du,du)-1]
    # Projection of the actual complete linear mode, plus the quadratic
    # correction if the new model wrote a regular pole/belt data export.
    t=np.linspace(0,np.pi/3,max(18,degree*4));ss=np.unique(np.r_[np.linspace(0,np.pi/2,91),np.linspace(np.pi/2,field.T,91)])
    bb0,bj,_=field.product(ss,t);is_cap=ss<=np.pi/2
    VV=np.zeros_like(bb0[0])
    a=ss[is_cap];u0=np.tan(a/2)**3
    VV[is_cap]=sphere.positions(np.maximum(a,1.e-10),t,sphere.sphere_base,3,u0,u0,np.zeros_like(u0))
    a=ss[~is_cap]-np.pi/2;u0,v0=sphere.homogeneous(3,field.base,0.,field.L)(a)
    VV[~is_cap]=sphere.positions(a,t,field.base,3,u0,v0,np.zeros_like(a))
    BB=bj[0].reshape(-1,nb);linear=lstsq(BB@Z,VV.ravel()-BB@fixed,cond=1.e-10)[0]
    path=next(out.glob('fixed-model-expansion/matched-sphere-n640.npz'))
    with np.load(path) as coeff:
        WW=np.empty_like(VV)
        for mask,xk,yk,offset in [(is_cap,'north_s','north_second',0.),(~is_cap,'belt_s','belt_second',np.pi/2)]:
            grid=coeff[xk];sample=np.clip(ss[mask]-offset,grid[0],grid[-1])
            values=CubicSpline(grid,coeff[yk],axis=0)(sample)
            fourier=np.fft.fft(values,axis=1)/values.shape[1]
            modes=np.fft.fftfreq(values.shape[1],d=1/values.shape[1])
            WW[mask]=np.einsum('rmc,mu->ruc',fourier,np.exp(1j*modes[:,None]*t)).real
    quadratic=lstsq(BB@Z,WW.ravel(),cond=1.e-10)[0]
    previous=None;history=[]
    for amp in amplitudes:
        if previous is None:init=linear*amp+quadratic*amp**2
        else:init=previous+(amp-last)*linear+(amp**2-last**2)*quadratic
        rr=least_squares(lambda v:data(v,amp,False),init,jac=lambda v:data(v,amp,True),method='trf',
                         max_nfev=65,ftol=3.e-12,gtol=2.e-11,xtol=3.e-12)
        previous=rr.x;last=amp;c=fixed*amp+Z@previous
        row=dict(amp=amp,material_equator_height=float(-(2/len(eu))*np.sum((ob[0]+bb[0]@c)[0,:,2]*np.cos(3*eu))),
                 degree=degree,radial_sections=sections,physical_unknowns=nb-1,nfev=rr.nfev,
                 work_max_component=float(np.max(abs(rr.fun))),cost=float(rr.cost))
        hold=np.unique(np.r_[np.linspace(.00011,np.pi/2,93),np.linspace(np.pi/2,field.T,91)])
        hu=np.linspace(0,np.pi/3,47)+.00017;pieces=[]
        for chunk in np.array_split(hold,16):
            ob2,bb2,pp=field.product(chunk,hu,True);pieces.append(stats(ob2,bb2,pp,c))
        row['held']={k:(min if k.startswith('min_') else max)(z[k] for z in pieces) for k in pieces[0]}
        history.append(row)
        print('WHOLE_FINITE_REFLECTED_SPHERE',json.dumps(row),flush=True)
        np.savez_compressed(out/f'whole-m{degree}-s{sections}-h{amp:.4f}.npz',coefficients=c,
                            radial_knots=field.sp.t,angular_blocks=np.array([f'{q}{h}' for q,h in field.blocks]),
                            half_length=field.L,reference_shape=[model['a'],model['b']],summary=json.dumps(row))
        (out/f'whole-m{degree}-s{sections}-history.json').write_text(json.dumps(history,indent=2))
def main(out):
    out.mkdir(parents=True,exist_ok=True);choice=model(out)
    expansion=out/'fixed-model-expansion';expansion.mkdir(exist_ok=True)
    sphere.belt_base=prof.builder(choice['a'],choice['b'])
    sphere.calculation(640,choice['L'],expansion,.002)
    for d,n in [(3,3),(5,4)]:
        run(choice,d,n,[.005,.02,.05,.10,.16,.24],out)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)
