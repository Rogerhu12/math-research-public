"""Free the original outer southern collar and vary the actual first turn on one restored sphere."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import BSpline, CubicSpline

from r938_fit_the_complete_two_turn_world_and_both_invertible_material_coordinates_on_the_fitted_smyth_annulus import (
    Fit, Labels, PER, changed, clean, dataset, dot, initialize_geometry, layout, mag,
    quarter_read, quintic, restore, sparse, spectral_geometry, with_hard,
)
from r938_release_the_size_and_terminal_turn_of_the_flat_rolled_southern_polar_receiver import ReleasedReceiver

PIVOT=np.array([0.,0.,1.06])
radial=Polynomial([0.,1.])
pulse=radial**3*(1-radial)**3

def smooth(x,lo,hi):
    width=hi-lo
    t=np.clip((x-lo)/width,0.,1.)
    a,b,c=quintic(t)
    mask=(x>lo)&(x<hi)
    return a,b*mask/width,c*mask/width**2

def envelope(x,lo,hi):
    width=hi-lo
    t=np.clip((x-lo)/width,0.,1.)
    return tuple(64*pulse.deriv(j)(t)/width**j*((x>lo)&(x<hi)) for j in range(3))

def angular_fields(nodes,u):
    sites=np.asarray(nodes)
    count=len(sites);k=np.arange(count//2+1)
    c=np.fft.rfft(sites,axis=0)/count;c[1:]*=2
    if count%2==0:c[-1]*=.5
    phase=np.exp(1j*u[:,None]*k)
    return [((phase*(1j*k)**j)@c).real for j in range(3)]

def combine(a,b,t,dt,ddt):
    w=t[:,None,None];v=dt[:,None,None];acc=ddt[:,None,None]
    diff=b-a
    z=a+w[None,...]*diff
    z[1]+=v*diff[0];z[3]+=2*v*diff[1]+acc*diff[0];z[4]+=v*diff[2]
    return z

def turn_vector(x,axis,angle):
    co=np.cos(angle);si=np.sin(angle)
    return x*co+np.cross(axis,x)*si+axis*np.sum(axis*x,axis=-1,keepdims=True)*(1-co)

def pose_jets(jets,x,pose):
    az,beta,up=pose
    axis=np.array([np.cos(az),np.sin(az),0.])
    t,tp,tpp=smooth(x,.31,1.04)
    ang=(beta*t)[:,None,None];ap=(beta*tp)[:,None,None];app=(beta*tpp)[:,None,None]
    y,yx,yu,yxx,yxu,yuu=jets
    v=y-PIVOT
    def R(z):return turn_vector(z,axis,ang)
    def A(z):return np.cross(axis,z)
    z=np.array([0.,0.,up])
    return np.asarray([PIVOT+R(v)+t[:,None,None]*z,R(yx+ap*A(v))+tp[:,None,None]*z,
      R(yu),R(yxx+2*ap*A(yx)+app*A(v)+ap*ap*A(A(v)))+tpp[:,None,None]*z,
      R(yxu+ap*A(yu)),R(yuu)])

class Extended:
    def __init__(self,old,par,state,inner):
        self.old=old;self.L=old.L;self.inner=inner
        self.cut,bend,pole,az,self.phase=par[:5]
        self.cap=ReleasedReceiver(self.cut,bend,pole,az,start=.17)
        self.end=1+(self.cut-inner)/self.L
        self.centers=list(zip(state['centers'],state['directions'],state['supports']))
        self.cs=state['coefficients'][-1,:len(self.centers)]
        self.nodes=old.position_nodes(np.array([1.]))
        self.nodes=[v[0] for v in self.nodes]
        self.pose=(0.,0.,0.)

    def unposed(self,q,u):
        x=q*self.end
        north=x<=1
        z=np.empty((6,len(q),len(u),3))
        if np.any(north):
            data=initialize_geometry(dataset(self.old,x[north],u),self.centers,False)
            z[:,north]=changed(data,self.cs).reshape(6,north.sum(),len(u),3)
        if np.any(~north):
            xs=x[~north];delta=xs-1
            angles=[angular_fields(A,u) for A in self.nodes]
            dx=delta[:,None,None]
            p=np.asarray([angles[0][0]+dx*angles[1][0]+dx**2*angles[2][0]/2,
                          angles[1][0]+dx*angles[2][0],
                          angles[0][1]+dx*angles[1][1]+dx**2*angles[2][1]/2,
                          np.broadcast_to(angles[2][0],(len(xs),len(u),3)),
                          angles[1][1]+dx*angles[2][1],
                          angles[0][2]+dx*angles[1][2]+dx**2*angles[2][2]/2])
            cap=np.asarray(self.cap.jet((self.cut-self.L*delta)[:,None],u[None,:]+self.phase))
            cap*=np.array([1,self.L,1,self.L**2,self.L,1])[:,None,None,None]
            z[:,~north]=combine(p,cap,*smooth(delta,0.,.040))
        return z

    def representation(self,q,u):
        z=pose_jets(self.unposed(q,u),q*self.end,self.pose)
        return z*np.array([1,self.end,1,self.end**2,self.end,1])[:,None,None,None]

    def lower_jets(self,r,u):
        y=self.cap.jet(r,u+self.phase)
        az,beta,up=self.pose
        axis=np.array([np.cos(az),np.sin(az),0.])
        return (PIVOT+turn_vector(y[0]-PIVOT,axis,beta)+np.array([0.,0.,up]),)+tuple(
            turn_vector(a,axis,beta) for a in y[1:])

    def hard(self,north,nr,nu):
        r=np.unique(np.r_[np.linspace(0,self.inner,nr),self.cap.inner,self.cap.flat])
        unit=PER*np.arange(nu)/nu
        X,T,U,*_=self.lower_jets(r[:,None],unit[None,:])
        N=np.cross(T,U)
        az,beta,_=self.pose
        N[0]=turn_vector(np.array([0.,0.,-1.]),np.array([np.cos(az),np.sin(az),0.]),beta)
        N/=mag(N)[...,None]
        return np.vstack((north[0],X.reshape(-1,3))),np.vstack((north[1],N.reshape(-1,3)))

def read_jets(data,u):
    # All periodic derivatives are from one trigonometric interpolant, including its real Nyquist term.
    return angular_fields(data,u)

def controls(q,u,obj,north_norm):
    n,m=len(q),len(u);shape=(6,n*m,3)
    def tensor(b,d):
        v,vq,vqq=[z[:,None,None] for z in b];j,ju,juu=[z[None,...] for z in d]
        return np.asarray([v*j,vq*j,v*ju,vqq*j,vq*ju,v*juu]).reshape(shape)
    Ns=read_jets(north_norm,u)
    for w in [.016,.036,.080]:
        width=w/obj.end
        # Scale the first group in approximate units of physical normal curvature.
        b=[v*width**2*(obj.L*obj.end)**2/64 for v in envelope(q,0,width)]
        for k,ph in [(0,0.),(2,0.),(2,-np.pi/2),(4,0.)]:
            z=k*u+ph;c=np.cos(z)[:,None];s=(-k*np.sin(z))[:,None]
            yield tensor(b,[c*Ns[0],s*Ns[0]+c*Ns[1],-k*k*c*Ns[0]+2*s*Ns[1]+c*Ns[2]])
    q0=1/obj.end
    for lo,hi in [(q0*.40,min(.999,q0*1.17)),(q0*.74,.999)]:
        b=envelope(q,lo,hi)
        for axis in ['radial','vertical']:
            if axis=='radial':
                fr=np.stack((np.cos(u),np.sin(u),np.zeros(m)),axis=-1)
                fp=np.stack((-np.sin(u),np.cos(u),np.zeros(m)),axis=-1);fpp=-fr
            else:
                fr=np.tile([0.,0.,1.],(m,1));fp=np.zeros_like(fr);fpp=fp
            for k,ph in [(0,0.),(1,0.),(1,-np.pi/2),(2,0.),(2,-np.pi/2)]:
                z=k*u+ph;c=np.cos(z)[:,None];s=(-k*np.sin(z))[:,None]
                yield tensor(b,[c*fr,s*fr+c*fp,-k*k*c*fr+2*s*fp+c*fpp])

class FixedClock(Labels):
    def __init__(self,obj,state,hard_z):
        self.end=obj.end;self.length=obj.L;self.cut=obj.cut
        self.p0=float(hard_z['P']);self.v0=float(hard_z['v'])
        self.k0=float(np.median(hard_z['K'])) if 'K' in hard_z else None
        if self.k0 is None:
            self.k0=float(np.median(hard_z['ell']*hard_z['n']-hard_z['m']**2))
        old=Labels.__new__(Labels);self.old=old
        old.ref=CubicSpline.construct_fast(state['reference_c'],state['reference_x'])
        old.bank=CubicSpline.construct_fast(state['longitude_c'],state['longitude_x'])
        old.k=np.arange(1,old.bank.c.shape[-1]+1)
        old.knots=state['radial_knots'];old.nr=len(old.knots)-4
        old.basis=BSpline(old.knots,np.eye(old.nr),3)
        old.f=np.array([0,2,2,4,4]);old.off=np.array([0.,0.,-np.pi/2,0.,-np.pi/2]);old.n=old.nr*len(old.f)
        co=state['coefficients'][-1,len(state['centers']):]
        self.ct,self.cw,self.cr=np.split(co,[old.n,2*old.n])
        self.f=np.array([0,1,1,2,2,4,4]);self.off=np.array([0,0,-np.pi/2,0,-np.pi/2,0,-np.pi/2])
        self.knots=np.r_[np.zeros(4),.24,.47,1/obj.end,.94,np.ones(4)]
        self.nr=len(self.knots)-4;self.basis=BSpline(self.knots,np.eye(self.nr),3)
        self.n=self.nr*len(self.f)

    def fixed(self,s):
        safe=np.clip(s,0.,1.)
        b,_=self.old.radial(safe)
        base=self.old.ref(safe)+b@self.cr.reshape(self.old.nr,2)
        native_length=self.length*s
        pn=self.p0+self.v0*native_length-(self.k0*self.p0/2)*native_length**2
        begin=smooth(s,0.,.029)[0]
        start=np.column_stack((np.full_like(s,np.log(self.length)),np.log(np.maximum(pn,.1))))
        base=start+begin[:,None]*(base-start)
        tail=smooth(s,.960,.992)[0]
        r=self.cut+self.length*(1-s)
        end=np.column_stack((np.full_like(s,np.log(self.length)),np.log(np.maximum(r,.05))))
        a,p=np.exp(base+tail[:,None]*(end-base)).T
        return a*self.end,p

    def clock(self,q,u,ct,cw,cr,output=False):
        if np.any(cr):raise ValueError('The complete reference is fixed')
        x=self.end*q
        a,ax,au=self.old.wave(np.minimum(x,1.),u,self.ct)
        f,fx,fu=self.wave(q,u,ct);t=(x+a)/self.end+f
        if t.min()<-.01 or t.max()>1.01:raise ValueError('The new material chart left the annulus')
        tx=1+ax+fx;tu=au/self.end+fu
        s=self.end*t;v=np.clip(s,0.,1.);v0=np.zeros(self.old.n)
        w=self.old.clock(v,u,v0,self.cw,self.cr)
        g,gx,gu=self.wave(t,u,cw)
        # Both old angular corrections vanish on neighborhoods of the old terminal circle.
        theta=w[1]+g;wt=self.end*w[4]+gx;wu=w[5]+gu
        A,P=self.fixed(s)
        return t,theta,tx,tu,wt,wu,A,P

class RigidCap:
    def __init__(self,world):self.world=world;self.cut=world.inner
    def jet(self,r,u):return self.world.lower_jets(r,u)

def prepare(obj,q,u,base,normals,cache):
    x=q*obj.end
    z=pose_jets(base,x,obj.pose)*np.array([1,obj.end,1,obj.end**2,obj.end,1])[:,None,None,None]
    X,U=np.meshgrid(q,u,indexing='ij')
    row=dict(x=X.ravel(),u=U.ravel(),dims=X.shape,jets=z.reshape(6,-1,3))
    if cache:row['basis']=np.asarray(list(controls(q,u,obj,normals)))
    return row

def evaluate(opt,data,co,hard,r,cap,native,all_tests):
    stat,field=opt.read(data,co,[],report=True)
    n,m=data['dims'];state={'X':field['X'].reshape(n,m,3),'N':field['N'].reshape(n,m,3)}
    stat['grid']=[n,m]
    stat['signed_world']=with_hard(state,hard,r)
    signed=stat['signed_world']
    physical=signed['D_lower']/10
    stat['necessary_radius_lower']=physical
    stat['curvature_times_necessary_radius_lower']=stat['max_curvature']*physical
    if all_tests:
        stat['quarter']=quarter_read(data,field,cap,native['X'],native['u'],physical)
    return stat,field

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());out=Path(sys.argv[2]);beg=time.perf_counter_ns()
    state_path=Path('whole-world-controls-and-coordinate-definition.npz')
    state=np.load(state_path);native=np.load('restored-fine.npz')
    obj,par,_=restore('physical-longitude-8-1-1-definition.npz','two-ended-spatial-turn-8-registered-definition.npz')
    world=Extended(obj,par,state,cfg['inner_radius'])
    assert world.cap.flat<world.inner<world.cap.start and world.inner<world.cut
    norm=native['F'][:,:,2];norm=norm/mag(norm)[:,None]
    old_x=native['cloud_X'].reshape(-1,3);old_n=native['cloud_N'].reshape(-1,3)
    north=sparse(old_x,old_n/mag(old_n)[:,None],1050)
    labels=FixedClock(world,state,native);R=cfg['radius']
    assert np.min(np.diff(labels.knots))>=0
    rec=dict(parent_sha256=hashlib.sha256(state_path.read_bytes()).hexdigest(),parent_stage=str(state['names'][-1]),
        previous_LPs_repeated=0,previous_transports_repeated=0,physical_end=float(world.end),
        true_southern_flat_circle=world.inner,old_southern_cut=world.cut,poses=[],steps=[],held=[])
    def save():
        rec['elapsed_ns']=time.perf_counter_ns()-beg
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(rec,indent=2,default=clean)+'\n');tmp.replace(out/'summary.json')
    save()
    def stations(n,off):
        near=np.r_[.00018,.00052,.0011,.0021,.0032,.004,.0049,.0063,.0082,.0105,.014,.0194,.027,.04,.055,.077,
                   .137,.183,.191,.283,.913,.935,.957,.983,.998,1.,1.004,1.010,1.019,1.028,1.039,1.050]/world.end
        return np.unique(np.r_[0.,(np.arange(n)+off)/n,near,1.])
    qw=stations(25,.43);uw=PER*np.arange(56)/56
    qg=stations(39,.12);ug=PER*(np.arange(69)+.27)/69
    bwork=world.unposed(qw,uw);bguard=world.unposed(qg,ug)
    rank=[]
    for j,pose in enumerate(cfg['poses']):
        world.pose=pose
        hard=world.hard(north,14,59)
        obs=prepare(world,qg,ug,bguard,norm,False)
        opt=Fit(labels,cfg['controls'],hard,cfg)
        stat,field=evaluate(opt,obs,opt.co,hard,R,RigidCap(world),native,False)
        signed=stat['signed_world'];peak=max(signed['self_signed'])
        score=stat['gram']+1.6*max(stat['max_curvature']/cfg['curvature_goal']-1,0)+27*max(peak,0)
        south=world.lower_jets(np.array(0.),np.array(0.))[0]
        axis=PIVOT-south
        # Only vertical translation of the tilted receiver can move its axis off the north pole.
        dist=abs(pose[2]*np.sin(pose[1]))
        margin=abs(axis[2])/np.sqrt(2)-np.linalg.norm(axis[:2])
        row=dict(index=j,pose=pose,pole=south.tolist(),separation_metric=margin,northern_pole_axis_distance=dist,
                 selected_cost=score,actual=stat)
        assert margin>.913 and dist<.281
        rec['poses'].append(row);rank.append((score,j))
        print('RELEASED_POSE',json.dumps(row,default=clean),flush=True);save()
    j=min(rank)[1];world.pose=cfg['poses'][j];rec['selected']=j
    hard=world.hard(north,28,119)
    work=prepare(world,qw,uw,bwork,norm,True);guard=prepare(world,qg,ug,bguard,norm,True)
    nc=len(work['basis']);assert nc==cfg['controls']
    opt=Fit(labels,nc,sparse(*hard,650),cfg)
    opt.bounds[:12]=2.6;opt.bounds[12:nc]=.028
    opt.bounds[nc:nc+labels.n]=.012;opt.bounds[nc+labels.n:nc+2*labels.n]=.033
    versions=[('initial',opt.co.copy())]
    for phase,ids,limit in [('north',list(range(12)),cfg['first_steps']),
        ('whole',list(range(nc+2*labels.n)),cfg['whole_steps'])]:
        got=0
        for k in range(limit):
            row=opt.step(work,guard,ids);row.update(phase=phase,step=k)
            rec['steps'].append(row);print('RELEASED_STEP',json.dumps(row,default=clean),flush=True);save()
            if not row['accepted']:break
            got+=1
        if got:versions.append((phase,opt.co.copy()))
    np.savez_compressed(out/'released-south-and-northern-turn-definition.npz',
        old_parameter_end=world.end,inner_radius=world.inner,pose=np.asarray(world.pose),
        names=np.asarray([k for k,c in versions]),coefficients=np.asarray([c for k,c in versions]),
        angular_hard_normals=norm,old_parameters=par)
    for nr,nu,off in cfg['held']:
        q=stations(nr,off);u=layout(nu,1+off)
        obs=prepare(world,q,u,world.unposed(q,u),norm,False)
        # Full tensor columns on the held grid are streamed to avoid a second large temporary.
        base=obs['jets'].copy()
        geom=[base.copy() for _ in versions]
        for i,field in enumerate(controls(q,u,world,norm)):
            for pos,(name,c) in enumerate(versions):
                geom[pos]+=c[i]*field
        for k,(name,c) in enumerate(versions):
            obs['jets']=geom[k];fixed=c.copy();fixed[:nc]=0
            stat,field=evaluate(opt,obs,fixed,hard,R,RigidCap(world),native,True)
            sx=world.L*world.end
            hlo=native['X'];T,E,N=[native['F'][:,:,l] for l in range(3)]
            P=float(native['P']);v=float(native['v'])
            left=[hlo,T,P*E,-native['n'][:,None]*N,v*E-P*native['m'][:,None]*N,-P*v*T-P**2*native['ell'][:,None]*N]
            # Return complete right jets at original angles, and native full-angle left without interpolation.
            test=world.representation(np.array([0.,1.]),native['u'])
            right=world.lower_jets(world.inner,native['u'])
            scale=[1,sx,1,sx*sx,sx,1]
            stat['two_fixed_rim_errors']=[[float(np.max(mag(test[h,end]/scale[h]-target[h]))) for h in range(6)]
                                           for end,target in enumerate([left,right])]
            stat['name']=name;stat['pose']=world.pose
            print('RELEASED_HELD',json.dumps(stat,default=clean),flush=True)
            rec['held'].append(stat);save()
            if k==len(versions)-1:
                np.savez_compressed(out/('released-fine-'+str(nu)+'.npz'),q=q,u=u,**field)
    rec['complete']=True;save()
    print('RELEASED_TOTAL',json.dumps(dict(poses=len(rank),steps=len(rec['steps']),elapsed_ns=rec['elapsed_ns'])),flush=True)

if __name__=='__main__':
    main()
