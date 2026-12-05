"""Change the whole physical shoulder at fixed perimeter, then measure both polar connecting annuli."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly
from scipy.spatial import cKDTree
from numpy.polynomial.polynomial import polyder,polyval

import r938_develop_both_complete_native_resolutions_of_the_larger_relief_waist_and_save_all_registered_shoulder_jets as inlet
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as graph

TAU=2*np.pi
orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
card=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]])


class TurnAverage:
    def __init__(self,original,beta):
        self.original=original;self.beta=beta;self.R=original.R

    def radius(self,theta):
        p=self.original.radius(theta-self.beta);m=self.original.radius(theta+self.beta)
        return tuple((a+b)/2 for a,b in zip(p,m))

    def evaluate(self,theta):
        marks=[];points=[]
        for sign in (-1,1):
            a=sign*self.beta;t=np.asarray(theta)-a
            u,X=self.original.evaluate(t)
            marks.append(u+TAU*np.floor(t/TAU))
            c,s=np.cos(a),np.sin(a)
            rot=np.array([[c,-s,0],[s,c,0],[0,0,1]])
            points.append(X@rot.T)
        return (marks[0]+marks[1])/2,(points[0]+points[1])/2


def read_registered(raw,u,rho,rhot,query):
    """One periodic quintic angular interpolation of each of the three radial primaries."""
    n=len(u);k=np.fft.rfftfreq(n,1/n);ik=1j*k;ik[-1]=0.
    hat=np.fft.rfft(raw,axis=1)
    first=np.fft.irfft(hat*ik[None,:,None],n=n,axis=1)
    second=np.fft.irfft(hat*(-k*k)[None,:,None],n=n,axis=1)
    columns=np.stack((raw,first/rho[None,:,None],
        second/rho[None,:,None]**2-first*(rhot/rho**3)[None,:,None]),axis=1)
    end=np.r_[u,u[0]+TAU]
    q=u[0]+(query-u[0])%TAU
    i0=np.clip(np.searchsorted(end,q,side='right')-1,0,n-1)
    h=end[i0+1]-end[i0];t=(q-end[i0])/h
    answer=np.zeros((6,len(q),3))
    for row,(ri,ai) in enumerate(orders):
        for side,position in enumerate((t,1-t)):
            knots=(i0+side)%n
            for d,C in enumerate(card):
                sign=1 if side==0 else (-1)**(ai+d)
                w=sign*polyval(position,polyder(C,ai))*h**(d-ai)
                answer[row]+=w[:,None]*columns[ri,d,knots]
    return answer


def saturate(x,width):
    """An increasing C2 arm, with derivative one at the rim and zero past its collar."""
    t=x.a[0];z=np.clip(t/width,0.,1.)
    v=width*(z-2.5*z**4+3*z**5-z**6)
    d=1-z**3*(10-15*z+6*z*z)
    dd=-30*z*z*(1-z)**2/width
    return x.chain(v,d,dd)


class ConvexLeg(graph.Cylinder):
    def radial_graph(self,t,phi):
        l,r=self.edges;lo=l.z(phi);hi=r.z(phi);D=hi-lo
        wl,wr=self.shape_width
        fl=saturate(t,wl);fr=saturate(1-t,wr)
        w=(t-fl+fr-wr/2)/(1-(wl+wr)/2)
        lower=D*fl;upper=-D*fr
        def point(edge,offset):
            return (edge.logR(phi)+edge.logR_z(phi)*offset+.5*edge.logR_zz(phi)*offset*offset).exp()
        rad=(1-w)*point(l,lower)+w*point(r,upper)
        z=(1-w)*(lo+lower)+w*(hi+upper)
        return np.stack([(rad*phi.cos()).a,(rad*phi.sin()).a,z.a],axis=-1)


def clock_values(clock,S,alpha,L,x):
    p,v,pp,_=clock.data(clock.end)
    b=BPoly.from_derivatives([0.,L],[[p,v,pp],
        [S*np.sin(alpha),-np.cos(alpha),-np.sin(alpha)/S]])
    if b.c.min()<=0:raise ArithmeticError('The clamped reference radius lost positivity')
    return b(x*L),b.c[:,0]


def normal(W):
    N=np.cross(W[2],W[1]);d=np.linalg.norm(N,axis=1)
    if d.min()<=0:raise ArithmeticError('Singular physical tangent plane')
    return N/d[:,None]


def entire(W,x,u,clock,options,cloud):
    L=options['bridge_length'];b,h,q,H=options['cap'];S=b/h;alpha=h*q
    P,coeff=clock_values(clock,S,alpha,L,x)
    T=W[1]/L;U=W[2]/P[:,None]
    fr=np.stack((T,U),axis=1);I=fr@fr.transpose(0,2,1)
    mu=np.linalg.eigvalsh(I);N=normal(W);II=np.zeros_like(I)
    for i,j,jet,factor in ((0,0,W[3],np.full_like(x,L*L)),(0,1,W[4],L*P),(1,1,W[5],P*P)):
        II[:,i,j]=II[:,j,i]=-np.sum(jet*N,axis=1)/factor
    ci=np.linalg.inv(np.linalg.cholesky(I));shape=np.linalg.eigvalsh(ci@II@ci.transpose(0,2,1))
    theta=np.linspace(.012,alpha,19);az=TAU*np.arange(143)/143
    cap=graph.cap_six(S,h,H,theta[:,None],az[None,:]).reshape(6,-1,3)
    hardX,hardN=cloud
    X=np.vstack((W[0],cap[0],hardX,[0,0,H]));n=np.vstack((N,normal(cap),hardN,[0,0,1]))
    X=np.vstack((X,-X));n=np.vstack((n,-n))
    tree=cKDTree(X);r=.36
    depths=[]
    for sg in (-1,1):
        d,ids=tree.query(X+sg*r*n,k=min(35,len(X)))
        far=np.linalg.norm(X[ids]-X[:,None,:],axis=2)>.06
        nearest=np.min(np.where(far,d,np.inf),axis=1)
        depths.append(float((r-nearest).max()))
    ix=np.unravel_index(np.argmax(abs(shape)),shape.shape)[0]
    return dict(ordered_ball_depth=depths,radius=r,points=len(X),
        diameter_on_antipodal_sample=2*float(np.linalg.norm(X,axis=1).max()),max_abs_y=float(abs(X[:,1]).max()),
        gram=float(abs(mu-1).max()),eigen=[float(mu.min()),float(mu.max())],k=float(abs(shape).max()),
        curvature_site=[float(x[ix]),float(u[ix])],p_bernstein=coeff.tolist(),
        minimum_horizontal=float((np.sum(W[0,:,:2]*N[:,:2],axis=1)-r*np.sum(N[:,:2]**2,axis=1)).min())),(mu,shape,N)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    options=cfg['operator'];clock=inlet.Clock(options);start=time.perf_counter_ns()
    doc=dict(phase=[],status='running')
    def file(name,**values):
        p=out/name;np.savez_compressed(p,**values);return inlet.file_info(p)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=out/'tmp.json';p.write_text(json.dumps(inlet.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(key,val):print('WIDENED_COMPLETE_POLAR_WORLD',key,json.dumps(inlet.plain(val),allow_nan=False),flush=True)
    b,h,q,H=options['cap'];S=b/h;alpha=h*q;L=options['bridge_length']
    angles=TAU*np.arange(options['edge_angles'])/options['edge_angles']
    held=TAU*(np.arange(277)+.372)/277
    right=graph.Edge(angles,graph.cap_six(S,h,H,alpha,angles))
    save()
    for beta in options['beta']:
        phase=dict(beta=beta,levels=[]);doc['phase'].append(phase);last=None
        rotation=(beta/options['beta'][-1])*np.pi/2
        for lev in options['levels']:
            n=lev['angles'];original=inlet.Waist(options,lev['turning_order']);wa=TurnAverage(original,beta)
            w0=wa.evaluate(np.array([0.,np.pi/2]))[1]
            if beta==0.:
                with np.load(src/options['base_rim']['name']) as old:
                    native_u=old['u'];rho=old['rho'];rhot=old['rhot'];L0=float(old['L'])
                    if abs(.30+old['x'][-1]*L0-clock.end)>1.e-12:raise ValueError('The archived half-length donor is missing')
                    full=old['radial_position_velocity_acceleration']
                    primary=full[-1]/np.array([1.,L0,L0**2])[:,None,None]
                if n!=options['levels'][-1]['angles']:continue
                raw=primary
                with np.load(src/'restored-early-shoulder-cloud.npz') as early:
                    cloudX=[early['X']];cloudN=[early['N']]
                for base in full[::max(1,len(full)//20)]:
                    T=base[1]/L0;k=1j*np.arange(len(native_u)//2+1);k[-1]=0.
                    U=np.fft.irfft(np.fft.rfft(base[0],axis=0)*k[:,None],n=len(native_u),axis=0)/rho[:,None]
                    N=np.cross(U,T);N/=np.linalg.norm(N,axis=1)[:,None]
                    stride=max(1,len(native_u)//613)
                    cloudX.append(base[0,::stride]);cloudN.append(N[::stride])
                cloudX=np.concatenate(cloudX);cloudN=np.concatenate(cloudN);stations=[];native_n=len(native_u)
            else:
                flow=inlet.native.Evolution(clock,wa,n)
                native_u=flow.u;rho=flow.rho;rhot=flow.rhot
                cloudX=[];cloudN=[];stations=[];previous=0.
                for j,s in enumerate(np.unique(np.r_[np.linspace(0,clock.end,options['stations']),.005,.03,.30])):
                    if j:flow.advance(previous,float(s),lev['max_step'],lev['cfl'])
                    real,shape,meas=flow.quantities(float(s))
                    raw=real[[0,1,3]].copy();stride=max(1,n//613)
                    cloudX.append(real[0,::stride]);cloudN.append(-flow.body[3,::stride])
                    stations.append(file(f'new-waist-{beta:.3f}-{n}-{j:02d}.npz',s=s,primary=raw,state=flow.state,
                        frame=flow.body,physical_six=real,shape_lmn=shape,metric=clock.data(float(s))))
                    previous=float(s)
                cloudX=np.concatenate(cloudX);cloudN=np.concatenate(cloudN);native_n=n
                restore=file(f'new-waist-{beta:.3f}-{n}-labels.npz',theta=flow.theta,u=native_u,rho=rho,rhot=rhot,
                    beta=beta,waist_X=wa.evaluate(flow.theta)[1],terminal_frame=flow.body,terminal_state=flow.state)
            U=read_registered(raw,native_u,rho,rhot,angles);H0=read_registered(raw,native_u,rho,rhot,held)
            cloudX=np.vstack((cloudX,U[0]));cloudN=np.vstack((cloudN,normal(U)))
            left=graph.Edge(angles,U);leg=ConvexLeg(left,right,L,options['physical_widths'],
                                                    options['phase_widths'],options['density_widths'])
            stamp=file(f'complete-widened-{beta:.3f}-{native_n}-definition.npz',edge_u=angles,lower=U,upper=right.W,
                registered_u=held,independent_lower=H0,beta=beta,phase=rotation,cap=options['cap'],bridge_length=L,
                physical_widths=leg.shape_width,phase_widths=leg.phase_width,density_widths=leg.density_width)
            row=dict(native_angles=native_n,stations=stations,definition=stamp,axial_supports=[w0[0,0],w0[1,1]],
                     donor_native=beta>0,layouts=[])
            if beta>0:row['restart']=restore
            p0=clock.data(clock.end)[0]
            row['edge']=inlet.rim_measures(H0,p0)[1]
            if last is not None:row['compared_six']=np.linalg.norm(H0-last,axis=2).max(axis=1).tolist()
            last=H0.copy();phase['levels'].append(row);save()
            for li,layout in enumerate(options['layouts']):
                nr,nu=layout
                xx=np.unique(np.r_[0.,1.,(np.arange(nr)+(.29+.26*li))/nr,
                                    np.geomspace(.00019,.085,18),1-np.geomspace(.00016,.075,18)])
                uu=TAU*(np.arange(nu)+.107+.229*li)/nu
                xx,uu=np.meshgrid(xx,uu,indexing='ij');x=xx.ravel();u=uu.ravel()
                W,gates=leg.field(x,u+rotation);measure,(e,k,N)=entire(W,x,u,clock,options,(cloudX,cloudN))
                for end,real in [(0,H0),(1,graph.cap_six(S,h,H,alpha,held))]:
                    Wd,_=leg.field(np.full_like(held,float(end)),held)
                    Wd=Wd/np.array([1,L,1,L*L,L,1])[:,None,None]
                    measure['independent_rim_six_'+str(end)]=np.linalg.norm(Wd-real,axis=2).max(axis=1).tolist()
                measure.update(min_chart_jacobian=float(gates['chart_jacobian'].min()),
                    min_density=float(gates['density_controls'].min()),
                    sampled_x=len(xx),sampled_angles=nu)
                measure['field']=file(f'whole-widened-{beta:.3f}-{native_n}-{li}.npz',
                    x=x,u=u,world_six=W,eigen=e,curvature=k,normal=N,definition=stamp['sha256'])
                row['layouts'].append(measure);emit('layout',dict(beta=beta,angles=native_n,layout=li,**measure));save()
    doc['status']='complete';save();emit('complete',dict(inner_ns=doc['inner_ns'],
        phase=[dict(beta=p['beta'],levels=[dict(native_angles=r['native_angles'],definition=r['definition'],
            layouts=r['layouts'],axial_supports=r['axial_supports'],compared_six=r.get('compared_six')) for r in p['levels']]) for p in doc['phase']]))


if __name__=='__main__':main()
