"""Recover the marked physical metric on the torus with the two real period-control cylinders."""
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import harmonic as H

D=H.D
R=1.003
B=D.f.BEND
SIDE=D.f.SIDE
END=D.f.SMOOTH
DIP=.0001
BETA=.048
L=2*np.pi*3.035
ORIGINAL_NODES=H.periodic_nodes
GLX,GLW=np.polynomial.legendre.leggauss(14)
GLX=(GLX+1)/2
GLW/=2


class Spine:
    def __init__(self,length):
        self.radius=B;self.side=SIDE
        arc=(np.pi*B-END-DIP)/2
        segments=[('up',END),('turn',arc),('down',DIP),('straight',length),
                  ('up',DIP),('turn',arc),('down',END)]
        self.segments=[]
        start=0.;angle=0.;point=0j
        for kind,width in segments:
            if width==0:continue
            self.segments.append((start,kind,width,angle,point))
            dp,angle_end,_,_=self.segment(kind,width,angle,np.array([width]))
            point+=dp[0];angle=float(angle_end[0]);start+=width
        self.y_center=-point.imag/2
        self.half=SIDE+start
        self.V=2*self.half
        self.fixed=(SIDE+start/2)/self.V
        self.length=length
        assert abs(angle-np.pi)<3e-14 and abs(point.real)<3e-14

    @staticmethod
    def segment(kind,width,angle,x):
        if kind=='straight':
            return x*np.exp(-1j*angle),angle+0*x,0*x,0*x
        if kind=='turn':
            u=x/B
            return B*np.exp(-1j*(angle+u/2))*u*np.sinc(u/(2*np.pi)),angle+u,1/B+0*x,0*x
        u=x/width
        def ant(v):
            a=v**4*(2.5-3*v+v*v)
            return a if kind=='up' else v-a
        def theta(v):return angle+(width/B)*ant(v)
        k=u**3*(10-15*u+6*u*u)
        kp=30*u*u*(1-u)**2/(width*B)
        if kind=='down':k=1-k;kp=-kp
        integral=x*(np.exp(-1j*theta(u[:,None]*GLX))@GLW)
        return integral,theta(u),k/B,kp

    def __call__(self,v):
        points=np.asarray(v)
        x,inv=np.unique(np.mod(points,self.V),return_inverse=True)
        sign=np.where(x<self.half,1.,-1.)
        v=np.mod(x,self.half)
        side=v<=SIDE
        p=np.empty(len(v),complex);a=np.zeros_like(v);sig=np.ones_like(v);sp=np.zeros_like(v)
        k=np.zeros_like(v);kp=np.zeros_like(v)
        if side.any():
            s=v[side];h,dh,sig[side],sp[side],j,jp=D.f.fixed_side(s)
            p[side]=s-SIDE/2+1j*(self.y_center+h)
            a[side]=np.arctan(dh);k[side]=-j;kp[side]=-jp
        dist=v-SIDE
        seg=np.searchsorted([s[0] for s in self.segments],dist,side='right')-1
        for j,(start,kind,width,angle,base) in enumerate(self.segments):
            use=(~side)&(seg==j)
            if use.any():
                d,theta,k[use],kp[use]=self.segment(kind,width,angle,np.clip(dist[use]-start,0,width))
                p[use]=SIDE/2+1j*self.y_center+base+d
                a[use]=-theta
        e=sign*np.exp(1j*a);p*=sign;z=np.zeros_like(v)
        vec=lambda v,w:np.column_stack([v.real,v.imag,w])
        return tuple(q[inv] for q in (vec(p,z),vec(e,z),vec(1j*e,z),vec(0*e,1+z),sig,sp,k,kp))

    def activate(self):
        global B,SIDE
        B=self.radius;SIDE=self.side;D.f.SIDE=SIDE
        D.R=R;D.V=self.V;D.M.spine=self
        def nodes(n,m):
            _,us=ORIGINAL_NODES(n,m)
            st=[0,SIDE,*[SIDE+a for a,_,_,_,_ in self.segments],self.half]
            for start,kind,width,_,_ in self.segments:
                if kind!='turn':
                    st.extend(SIDE+start+np.linspace(0,width,5))
            st=np.r_[st,self.fixed*self.V]
            st=np.r_[st,st+self.half]
            x=np.mod(np.r_[self.fixed+np.arange(n)/n,st/self.V,2*self.fixed-st/self.V],1)
            x=np.unique(np.round(x,13));x=x[x<1-1e-11]
            x=x[np.r_[True,np.diff(x)>2e-11]]
            return np.r_[x,1],us
        H.periodic_nodes=nodes


def energy(n,m,beta,length,chart=False):
    spine=Spine(length);spine.activate()
    mesh=H.Mesh(n,m,2);field=H.Field(mesh,beta/.075)
    out=field.solve(0.,full=chart)
    if chart:return spine,out[0],out[1]
    return 1/out['H'][0][0]


def forward(chart,uv):
    z=np.mod(np.atleast_2d(uv),1)
    M=chart.M
    i=np.searchsorted(M.x,z[:,0],side='right')-1
    j=np.searchsorted(M.y,z[:,1],side='right')-1
    ix=i*M.m+j
    s,t=((z-M.lo[ix])/M.scale[ix]).T
    return chart.base[ix]+s[:,None]*chart.e[ix]+t[:,None]*chart.f[ix]+(s*t)[:,None]*chart.h[ix]


def right_section(spine,chart,beta):
    # On the actual seam row the discrete harmonic map is piecewise linear.
    ur=chart.M.y
    loc=np.column_stack([np.full(len(ur)-1,spine.fixed),ur[:-1]])
    flat=forward(chart,loc)
    lon=float(np.mean(flat[:,0]));scatter=float(np.ptp(flat[:,0]))
    vals=np.r_[flat[:,1],flat[0,1]+1.]
    if np.min(np.diff(vals))<=0 or scatter>2e-7:raise ArithmeticError(('right section',scatter,np.min(np.diff(vals))))
    def raw(y):
        yp=(np.asarray(y)-vals[0])%1+vals[0]
        return np.interp(yp,vals,ur)
    def point(y):
        v=raw(np.atleast_1d(y));xyz,_=D.raw(np.full(len(v),spine.fixed*spine.V),2*np.pi*v,0.,beta)
        return xyz[:,0]
    return lon,raw,point


def end_translations(sp0,c0,sp1,c1):
    sp0.activate();marks=np.array([[sp0.fixed,.25],[sp0.fixed,.75]])
    hp=forward(c0,marks);d=hp[1,1]-hp[0,1]
    sp1.activate();lon,_,point=right_section(sp1,c1,BETA)
    Taxis=np.array([np.sin(BETA),0,np.cos(BETA)])
    def difference(y):return (point(y+d)-point(y))@Taxis
    grid=np.linspace(0,1,513);val=difference(grid)
    roots=[]
    for a,b,fa,fb in zip(grid[:-1],grid[1:],val[:-1],val[1:]):
        if fa==0:roots.append(a)
        if fa*fb<0:roots.append(brentq(lambda x:float(difference(x)[0]),a,b,xtol=2e-14))
    if not roots:raise ArithmeticError('no bracket for the marked equal-projection points')
    offsets=[(np.asarray([lon,r])-hp[0]+.5)%1-.5 for r in roots]
    # A short translation is an explicit continuous, reproducible choice for this mesh.
    choice=min(range(len(roots)),key=lambda i:float(np.linalg.norm(offsets[i])))
    return hp,offsets[choice],dict(roots=roots,translations=np.asarray(offsets).tolist(),chosen=choice,
                                   equal_projection_error=abs(float(difference(roots[choice])[0])))


def perimeter(beta):
    u=2*np.pi*np.arange(4096)/4096
    reduced=D.RHO-R+D.AMP*np.cos(u)**768
    speed=np.sqrt(1-np.sin(beta)*np.sin(2*u))
    return 2*np.pi*(R+np.mean(reduced*speed))


def density_moments(chart,row,modes):
    M=chart.M
    mass=0.;square=0.;integral=np.zeros(len(modes),complex)
    for uv,grad,w,(T,_) in zip(M.points,M.grad,M.weight,chart.field.raw):
        flat=forward(chart,uv)
        det=np.linalg.det(np.eye(2)+chart.pot[M.ids].swapaxes(-1,-2)@grad)
        if np.min(det)<=0:raise ArithmeticError('nonpositive quadrature Jacobian')
        density=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
        # Sum one mode at a time to keep native quadrature and material inversion independent.
        weights=w*density
        for j,k in enumerate(modes):integral[j]+=weights@np.exp(2j*np.pi*(flat@k))
        mass+=np.sum(weights);square+=np.sum(w*density*density/det)
    if abs(mass-row['area'])>1e-8:raise ArithmeticError('area mismatch')
    return integral/mass,np.sqrt(square)/mass


def fourier_conditions(states,data,laplace_lower=.007):
    modes=np.asarray([(k,j) for k in range(5) for j in range(-5,6) if k or j>0]+[(0,6),(0,7),(0,8)],int)
    ref,norm=density_moments(states[0][2],states[0][1],modes)
    target=data[0]['target'];qinv=np.diag([1/target,target])
    kmin=np.sqrt(min(target,1/target))
    factor=np.sqrt(np.einsum('ki,ij,kj->k',modes,qinv,modes))*norm/kmin
    epsilon=1e-6
    distortion=(1+epsilon)/(1-epsilon)
    e=(distortion-1)/np.sqrt(distortion)
    shortest=min(np.sqrt(target),1/np.sqrt(target))
    outer=shortest/4.1
    delta=epsilon
    uniform=2*delta+e*(1/(2*np.pi*kmin*np.sqrt(3*np.pi)*outer)+np.sqrt(np.log(2*outer/delta)/(2*np.pi))+np.sqrt(2*np.pi/np.log(2)))
    uniform_allowed=2*epsilon+2*np.pi*np.sqrt(np.einsum('ki,ij,kj->k',modes,qinv,modes))*uniform
    for i,(sp,z,c) in enumerate(states):
        val,rnorm=density_moments(c,z,modes) if i else (ref,norm)
        differences=abs(abs(val)-abs(ref));allowed=2*epsilon*(1+factor/np.sqrt(1-epsilon**2))
        allowed=np.minimum(allowed,uniform_allowed)
        idx=int(np.argmax(differences/allowed))
        # These are quadrature values of theoretical necessary observables, not enclosures.
        Eh=np.asarray(z['H']);nominal_gap=max(0.,1-1/np.linalg.det(Eh))*np.einsum('ki,ij,kj->k',modes,Eh,modes)
        nominal_trial_error=2*np.pi*np.sqrt(nominal_gap/(z['area']*laplace_lower))
        data[i].update(fourier_modes=modes.tolist(),raw_fourier=[val.real.tolist(),val.imag.tolist()],
                       order_two_quadrature_trial_error_indicator=nominal_trial_error.tolist(),
                       norm_of_area_density=rnorm,uniform_one_ppm_registration_bound=uniform,largest_one_ppm_mode_ratio=float(differences[idx]/allowed[idx]),
                       worst_mode=modes[idx].tolist(),worst_magnitude_difference=float(differences[idx]),
                       nominal_necessary_tolerance=float(allowed[idx]))
    
def work(n,m,times):
    start=time.monotonic()
    r0=energy(n,m,0.,0.)
    target=(1+2.75*np.sin(BETA)**2)*r0+.0001
    data=[];saved={};states=[]
    for j,t in enumerate(times):
        beta=BETA*t
        def err(ell):return energy(n,m,beta,ell)-target
        # Domain begins at a collapsed insert. A numerical root is recomputed on each spatial mesh.
        lo=0.;hi=.10
        if err(lo)>=0 or err(hi)<=0:raise ArithmeticError(('missing FE bracket',t))
        root=brentq(err,lo,hi,xtol=3e-10)
        sp,z,c=energy(n,m,beta,root,True)
        if c.det_min<=0:raise ArithmeticError(('discrete chart fold',t,c.det_min))
        states.append((sp,z,c))
        A0=z['area'] if j==0 else states[0][1]['area']
        scale=np.sqrt(A0/z['area']);p=perimeter(beta)
        data.append(dict(t=float(t),length=root,resistance=1/z['H'][0][0],target=target,
                         dual=z['H'][1][1],hodge_det=z['det'],chart_jmin=c.det_min,
                         raw_area=z['area'],scale=scale,scaled_circumference=p*scale,
                         scaled_cylinder_width=scale*root,base_area_per_squared_perimeter=(z['area']-2*p*root)/p**2))
        print('SLEEVE_ROOT',n,m,json.dumps(data[-1]),flush=True)
    fourier_conditions(states,data)
    tags,shift,endpoint=end_translations(states[0][0],states[0][2],states[-1][0],states[-1][2])
    ref=np.asarray(data[0]['raw_fourier']);ref=ref[0]+1j*ref[1]
    modes=np.asarray(data[0]['fourier_modes'])
    for t,r in zip(times,data):
        val=np.asarray(r['raw_fourier']);val=val[0]+1j*val[1]
        gap=np.abs(val-np.exp(2j*np.pi*(modes@(t*shift)))*ref)
        idx=int(np.argmax(gap));r.update(given_translation_mode=modes[idx].tolist(),
                                         given_translation_moment_gap=float(gap[idx]))
    nv,nu=37,113
    labels=np.stack(np.meshgrid((np.arange(nv)+.319)/nv,(np.arange(nu)+.217)/nu,indexing='ij'),axis=-1).reshape(-1,2)
    labels=np.vstack([labels,tags])
    for i,(t,(sp,z,c),r) in enumerate(zip(times,states,data)):
        sp.activate();uv,X,N,G,II,T=c.inverse(labels+t*shift)
        scale=r['scale'];X*=scale;G*=scale**2;II*=scale;T*=scale
        W,_=D.raw(uv[:,0]*sp.V,uv[:,1]*2*np.pi,0.,BETA*t)
        W*=scale
        den=np.sqrt(np.linalg.det(G))
        shape_G=G/den[:,None,None]
        if i==0:
            d0=den.copy();G0=G.copy();X0=X.copy()
        chol=np.linalg.inv(np.linalg.cholesky(G0))
        spec=np.linalg.eigvalsh(chol@G@chol.swapaxes(-1,-2))
        r.update(density_range=[float(np.min(den/d0)),float(np.max(den/d0))],
                 registered_gram_range=[float(spec.min()),float(spec.max())],
                 native_position_error=float(np.max(abs(W[:,0]-X))),
                 actual_mark_chord=np.linalg.norm(X[-1]-X[-2]),
                 mark_half_chord_change=abs(np.linalg.norm(X0[-1]-X0[-2])-np.linalg.norm(X[-1]-X[-2]))/2)
        for name,val in dict(uv=uv,X=X,N=N,G=G,II=II,native_six=W,canonical_tangents=T,density=den,shape=shape_G,
                             periodic_potential=c.pot,v_nodes=c.M.x,u_nodes=c.M.y).items():saved[f'{name}_{i}']=val
    saved['registered_labels']=labels;saved['terminal_translation']=shift;saved['phases']=times
    return dict(mesh=[n,m],target=target,initial_uninserted_resistance=r0,end=endpoint,rows=data,
                seconds=time.monotonic()-start),saved


def main():
    out=Path('result');out.mkdir(exist_ok=True)
    allrows=[]
    for j,(n,m,times) in enumerate([(42,112,np.linspace(0,1,9)),(76,184,np.array([0.,.5,1.]))]):
        report,data=work(n,m,times)
        np.savez_compressed(out/f'actual-period-cylinder-torus-harmonic-world-fields-{j}.npz',**data)
        allrows.append(report)
        (out/'independent-actual-period-cylinder-material-densities.json').write_text(json.dumps(allrows,indent=2)+'\n')
        print('REAL_SLEEVE_REGISTERED_METRICS',json.dumps(report),flush=True)


if __name__=='__main__':main()
