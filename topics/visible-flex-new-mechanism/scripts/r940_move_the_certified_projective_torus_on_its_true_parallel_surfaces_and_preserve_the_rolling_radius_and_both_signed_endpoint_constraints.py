"""Move the attained positive-pole torus along its own evolving unit normal with a certified rolling radius."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize_scalar
import two_sided_projective_contact as contact

projective=contact.projective
parent=contact.parent
RUN=48945601431
HASH='4a6108f8481a81f7eb2f3a7d3995521cc24ec446b86df04e7977715fa7cd494a'
CHOICE=1
OUT='certified_parallel_and_scale_laws_of_the_local_contact_projective_torus_on_its_fixed_initial_section_tensor.json'
PAR='selected_affine_in_time_parallel_and_scale_controls_after_the_local_contact_projective_world.npz'


def load(p):
    d=json.loads((p/contact.OUT).read_text())
    if not d['finished'] or d['selected']!=CHOICE or d['projective_trial']!=8:
        raise ValueError('different completed local contact projective world')
    K,t,den,ep,clock,cn,guards,at,A,ac,_=projective.recover(p)
    with np.load(p/contact.PAR,allow_pickle=False) as z:
        if int(z['source'])!=d['source'] or int(z['physical_affine'])!=ac or int(z['parent_trial'])!=8 or int(z['denominator'])!=contact.DEN:
            raise ValueError('the original projective tensor parameters changed')
        nodes=z['nodes'].copy();pole=z['poles'][CHOICE].copy();amp=z['factors'][CHOICE].copy()
        if np.any(pole[0]) or amp[0]!=contact.DEN or np.any(amp<contact.DEN):raise ValueError('uncertified initial section')
        sub=int(z['contact_subdivisions'])
    return K,t,den,ep,clock,cn,guards,at,A,nodes,pole,amp,sub,d


class World:
    def __init__(self,p):
        (self.K,self.tk,self.den,self.ep,self.clock,self.cn,self.guards,self.at,self.A,self.knots,
         self.pole,self.amp,self.sub,self.data)=load(p)
        self.cap=F(*self.ep['D_rational'])
        self.radius=self.cap/10
        self.unit=int(self.amp[-1])
        self.target=F(*self.data['static_reference_multiplier'])
        self.basis=contact.enclose_foot_grid(self.K,self.sub)

    def jet(self,t,q):
        i,a=parent.at(t,self.tk)
        raw=((1-a)*self.K[i]+a*self.K[i+1])/self.den
        L=projective.affine_at(self.at,self.A,t)
        k,b=parent.at(t,self.knots)
        c=((1-b)*self.pole[k]+b*self.pole[k+1])/contact.DEN
        h=((1-b)*self.amp[k]+b*self.amp[k+1])/contact.DEN
        cover=contact.normal_cover(self.K,self.tk,self.den,t,self.A,self.at,self.basis,self.sub)
        s=h*contact.floor_gauge(cover,c,float(self.radius),t)
        reg=parent.clock.material(q,t,self.clock,self.cn)
        jet=parent.core.parent.geom.Basis(reg[:,0]%1,*raw.shape[:2],2).jets(raw)@L
        x=jet[:,0]-raw.mean(axis=(0,1))@L
        w=1+x@c
        if np.min(w)<=0:raise ArithmeticError('invalid restored pole denominator')
        y=x/w[:,None];T=projective.push(x,jet[:,1:3],c)
        wc=jet[:,1:3]@c;U=jet[:,3:];left=[0,0,1];right=[0,1,1]
        second=(U-(U@c)[:,:,None]*y[:,None,:]-T[:,left]*wc[:,right,None]-T[:,right]*wc[:,left,None])/w[:,None,None]
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        b=(second@N[:,:,None])[...,0];G=T@T.swapaxes(1,2);B=np.empty_like(G)
        B[:,0,0]=b[:,0];B[:,0,1]=B[:,1,0]=b[:,1];B[:,1,1]=b[:,2]
        dN=-B@np.linalg.solve(G,T);J=reg[:,1:3]
        return s*y,s*(J@T),N,J@dN

    def white(self,q):
        _,T,_,_=self.jet(0.,q)
        return np.linalg.inv(np.linalg.cholesky(float(self.target)*(T@T.swapaxes(1,2))))

    def endpoint(self,nodes):
        u,v=map(int,nodes[-1]);old=projective.endpoints(self.K,self.den,self.A[-1],self.pole[-1],u,
                                                          self.clock,self.guards,self.ep)
        offset=abs(F(v,self.unit))*self.radius
        signs=[]
        for sign,a,b in old['signed']:
            value=F(a,b)-offset/self.cap
            signs.append([int(sign),value.numerator,value.denominator])
        image=F(*old['image'])-offset
        return dict(signed=signs,image=[image.numerator,image.denominator],
                    valid=all(10*a>3*b for _,a,b in signs) and image>0)


def lengths(T,Z):
    def coeffs(a,b):
        return np.column_stack((np.sum(a[:,0]*b[:,0],axis=1),
                                .5*np.sum(a[:,0]*b[:,1]+a[:,1]*b[:,0],axis=1),
                                np.sum(a[:,1]*b[:,1],axis=1)))
    return coeffs(T,T),2*coeffs(T,Z),coeffs(Z,Z)


def extrema(data,u,v):
    g=u*u*data[0]+u*v*data[1]+v*v*data[2]
    center=(g[:,0]+g[:,2])*.5
    rad=np.hypot((g[:,0]-g[:,2])*.5,g[:,1])
    return center-rad,center+rad


def controls(data,limit,unit):
    def cost(k):
        l,h=extrema(data,1.,k);m=l.min();M=h.max()
        u=max(1./(1.-abs(k)),np.sqrt(2./(m+M)));return max(1.-u*u*m,u*u*M-1.),u
    if limit:
        ks=np.linspace(-limit,limit,17)
        vals=np.array([cost(k)[0] for k in ks]);j=int(vals.argmin())
        a,b=ks[max(0,j-1)],ks[min(len(ks)-1,j+1)]
        sol=minimize_scalar(lambda x:cost(x)[0],bounds=(a,b),method='bounded',options={'xatol':1.e-9})
        choices=[0.,ks[j],float(sol.x)]
    else:choices=[0.]
    k=min(choices,key=lambda k:cost(k)[0]);_,u=cost(k)
    z=int(round(unit*u*k));y=max(unit+abs(z),int(round(unit*u)))
    return [y,z]


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    a=World(p);r=float(a.radius);qfn=parent.core.parent.points
    q=np.unique(np.vstack([qfn((43,47),.381),qfn((39,41),.747),*(np.asarray(g['q']) for g in a.guards)]),axis=0)
    W=a.white(q)
    # Differentiate independently in the actual registered labels at the terminal section.
    qq=q[::max(1,len(q)//11)][:11];_,_,_,DN=a.jet(1.,qq);delta=2.**-20
    ee=np.eye(2)*delta;test=np.concatenate([qq+ee[0],qq-ee[0],qq+ee[1],qq-ee[1]])%1
    vec=np.split(a.jet(1.,test)[2],4)
    fd=np.stack([(vec[0]-vec[1])/(2*delta),(vec[2]-vec[3])/(2*delta)],axis=1)
    normal_error=float(np.max(abs(fd-DN)))
    if normal_error>2.e-5*(1+np.max(abs(DN))):raise ArithmeticError(('registered normal derivative',normal_error))
    knots=np.unique(np.r_[a.knots,np.linspace(0,1,43),a.tk[::12],1.])
    controls_at=[]
    for t in knots:
        _,T,_,N=a.jet(t,q);data=lengths(W@T,W@(r*N))
        controls_at.append([[a.unit,0],*(controls(data,h,a.unit) if t>0 else [a.unit,0] for h in (0.,.025,.065,.145))])
    laws=np.array(controls_at,dtype=np.int64).swapaxes(0,1)
    # Reprice attenuated laws and blends toward a zero-offset admissible endpoint.
    for j in (2,3,4):
        for donor in (0,1):
            h=(laws[j]+laws[donor])//2;h[:,0]=np.maximum(a.unit+abs(h[:,1]),h[:,0])
            laws=np.concatenate((laws,h[None]))
    if np.any(laws[:,0,0]!=a.unit) or np.any(laws[:,0,1]) or np.any(laws[:,:,0]-abs(laws[:,:,1])<a.unit):
        raise ArithmeticError('failed complete continuous parallel tube cone')
    ends=[a.endpoint(law) for law in laws]
    D=dict(finished=False,parent=RUN,parent_zip=HASH,actual_choice=CHOICE,own_initial_diameter=a.ep['D_rational'],
           tube=[a.radius.numerator,a.radius.denominator],registered_normal_derivative_check=normal_error,invariant_initial_section_tensor=a.data['static_reference_multiplier'],
           endpoint=ends,nonzero_normal_nodes=np.count_nonzero(laws[:,:,1],axis=1).tolist())
    def save():(out/OUT).write_text(json.dumps(D))
    save()
    np.savez_compressed(out/PAR,parent=RUN,sha256=HASH,choice=CHOICE,denominator=a.unit,nodes=knots,exact_uv=laws)
    qf=np.unique(np.vstack([q,qfn((67,71),.553),qfn((61,59),.813),qfn((41,43),.279)]),axis=0);W=a.white(qf)
    ts=np.unique(np.r_[knots,a.tk,(a.tk[:-1]+a.tk[1:])/2,(np.arange(181)+.471)/181,(np.arange(157)+.719)/157])
    low=np.full(len(laws),np.inf);high=-low.copy();where=np.zeros((len(laws),2,3));H=[[] for law in laws]
    shape=(37,41);qh=qfn(shape,.419);check_times=set(np.r_[knots[::5],1.])
    max_error=0.
    for h,t in enumerate(ts):
        _,T,_,DN=a.jet(t,qf);g=lengths(W@T,W@(r*DN));i,b=parent.at(t,knots)
        if t in check_times:
            _,T0,_,DN0=a.jet(t,qh)
            j,z=parent.at(t,a.knots);c=((1-z)*a.pole[j]+z*a.pole[j+1])/contact.DEN
            x,Z,_=projective.frame(a.K,a.tk,a.den,a.clock,a.cn,qh,t,a.at,a.A)
            cover=contact.normal_cover(a.K,a.tk,a.den,t,a.A,a.at,a.basis,a.sub)
            h0=((1-z)*a.amp[j]+z*a.amp[j+1])/contact.DEN*contact.floor_gauge(cover,c,r,t)
            max_error=max(max_error,float(np.max(abs(T0-h0*projective.push(x,Z,c)))))
        for j,law in enumerate(laws):
            u,v=((1-b)*law[i]+b*law[i+1])/a.unit;l,m=extrema(g,u,v)
            ii=int(l.argmin());jj=int(m.argmax())
            if l[ii]<low[j]:low[j]=l[ii];where[j,0]=[t,*qf[ii]]
            if m[jj]>high[j]:high[j]=m[jj];where[j,1]=[t,*qf[jj]]
            if t in check_times:
                A=parent.PeriodicForms((u*T0+v*r*DN0).reshape(*shape,2,3))
                H[j].append([float(t),float(A.area),*A.H.ravel().tolist()])
        if (h+1)%140==0:D.update(priced=h+1,lower=low.tolist(),upper=high.tolist());save()
    if max_error>1.e-8:raise ArithmeticError(('mismatch at zero normal offset',max_error))
    peaks=np.maximum(1-low,high-1);ok=[j for j in range(2,len(laws)) if ends[j]['valid'] and D['nonzero_normal_nodes'][j] and peaks[j]<peaks[0]-1.e-8 and peaks[j]<peaks[1]-1.e-8]
    chosen=min(ok,key=lambda j:peaks[j],default=None)
    D.update(finished=True,selected=chosen,independent_grid=[len(ts),len(qf)],lower=low.tolist(),upper=high.tolist(),
             peaks=peaks.tolist(),worst=where.tolist(),periods_and_area=H,zero_offset_tangent_error=max_error);save()
    print('full signed normal parallel and ambient scale',chosen,D['independent_grid'],low,high,D['nonzero_normal_nodes'],max_error,flush=True)
    for i in ([0,1,chosen] if chosen is not None else [0,1]):
        print('fixed target and two true signed terminal witnesses',i,peaks[i],where[i],ends[i],flush=True)


if __name__=='__main__':main()
