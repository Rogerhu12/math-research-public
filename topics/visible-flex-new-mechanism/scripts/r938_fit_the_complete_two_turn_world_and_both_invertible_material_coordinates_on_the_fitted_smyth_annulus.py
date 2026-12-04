"""Joint finite deformation and two ordered material coordinates on one saved full physical sphere."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly, BSpline, CubicSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree

from r938_fit_a_physical_longitude_annulus_to_orthogonal_latitude_speed_expansion_and_curvature import FlowBridge, LongitudeSurface
from r938_read_two_stored_rim_turns_and_match_their_opposed_physical_longitude_flows import StoredTurn
from r938_release_the_size_and_terminal_turn_of_the_flat_rolled_southern_polar_receiver import ReleasedReceiver
from r938_measure_whole_spheres_after_the_true_curvature_diameter_and_normal_ball_tests_on_both_released_polar_meridians import with_hard, sparse, clean, sc, mag, layout, PER
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic

def dot(a,b):
    return np.einsum('...i,...i->...',a,b)

def window(x):
    start=.008; width=.105
    t=np.clip((np.minimum(x,1-x)-start)/width,0.,1.)
    w,d,dd=quintic(t)
    sign=np.where(x<.5,1.,-1.)
    active=(np.minimum(x,1-x)>start)&(np.minimum(x,1-x)<start+width)
    return w,d*sign*active/width,dd*active/width**2

def spectral_geometry(jets):
    X,Xx,Xu,Xxx,Xxu,Xuu=jets
    E,F,G=dot(Xx,Xx),dot(Xx,Xu),dot(Xu,Xu)
    area=np.cross(Xx,Xu);den=mag(area)
    N=area/den[:,None]
    a,b,c=[-dot(N,z) for z in (Xxx,Xxu,Xuu)]
    trace=(a*G+c*E-2*b*F)/den**2
    det=(a*c-b**2)/den**2
    disc=np.sqrt(np.maximum(0,trace**2-4*det))
    return N,np.stack(((trace-disc)/2,(trace+disc)/2),axis=-1),den

def restore(definition,turns):
    d=np.load(definition);z=np.load(turns)
    n,s=StoredTurn(z,'north'),StoredTurn(z,'south')
    obj=FlowBridge.__new__(FlowBridge);obj.north=n;obj.south=s
    obj.angles=d['angles'];obj.n=len(obj.angles);obj.a=n.terminal;obj.b=s.terminal
    obj.surface=LongitudeSurface(n,s);obj.surface.coefficients=d['shape_coefficients']
    obj.angle=BPoly(d['material_angle_c'],d['material_angle_x'])
    obj.mid_knots=d['mid_x'];obj.mid_arc=d['mid_arc'];obj.total=d['total'];obj.L=float(d['common_L'])
    return obj,z['parameters'],d

def dataset(obj,x,u):
    # Cache the complete original six columns only once on this genuinely new tensor grid.
    xx,v=np.meshgrid(x,u,indexing='ij')
    jets=obj.representation(x,u)
    return dict(x=xx.ravel(),u=v.ravel(),dims=xx.shape,jets=np.array([a.reshape(-1,3) for a in jets]))

def stations(data,number):
    jets=data['jets'];X=jets[0];N,k,_=spectral_geometry(jets);x=data['x'];u=data['u']
    peak=np.max(abs(k),axis=-1)
    candidates=(x>.05)&(x<.94)&(u<np.pi)
    peak=peak.copy();peak[~candidates]=-np.inf
    chosen=[]
    for j in range(number):
        if j<number//2:
            score=peak.copy()
            scale=.18
        else:
            score=np.ones_like(peak);score[~candidates]=-np.inf
            scale=.30
        for i in chosen:
            d=mag(X-X[i]);score-=np.maximum(0,1-d/(1.45*scale))*8.
        i=int(np.argmax(score));chosen.append(i)
    result=[]
    for j,i in enumerate(chosen):
        result.append((X[i],N[i],.29 if j<number//2 else .49))
    return result

def spatial_basis(data,centers):
    X,Xx,Xu,Xxx,Xxu,Xuu=data['jets'];r=data['x']
    c,cx,cxx=window(r)
    # Store basis times one direction only at evaluation. Broad world coordinates avoid angular compression.
    flip=np.array([-1.,-1.,1.])
    for center,normal,width in centers:
        field=np.zeros_like(data['jets'])
        for C,n in [(center,normal),(center*flip,normal*flip)]:
            D=X-C
            t=np.maximum(0.,1-dot(D,D)/width**2)
            b=t**4;first=-8*t**3/width**2;second=48*t**2/width**4
            vx,vu=dot(D,Xx),dot(D,Xu)
            bx,bu=first*vx,first*vu
            bxx=second*vx**2+first*(dot(Xx,Xx)+dot(D,Xxx))
            bxu=second*vx*vu+first*(dot(Xx,Xu)+dot(D,Xxu))
            buu=second*vu**2+first*(dot(Xu,Xu)+dot(D,Xuu))
            f=[c*b,c*bx+cx*b,c*bu,c*bxx+2*cx*bx+cxx*b,c*bxu+cx*bu,c*buu]
            field+=np.asarray(f)[...,None]*n
        yield field

def initialize_geometry(data,centers,cache):
    data['centers']=centers
    if cache:
        data['basis']=np.asarray(list(spatial_basis(data,centers)))
    return data

def changed(data,coeff):
    if not np.any(coeff):
        return data['jets']
    if 'basis' in data:
        return data['jets']+np.tensordot(coeff,data['basis'],axes=1)
    jets=data['jets'].copy()
    for a,b in zip(coeff,spatial_basis(data,data['centers'])):
        jets+=a*b
    return jets

class Labels:
    def __init__(self,obj,reference):
        self.ref=CubicSpline(reference['frozen_x'],np.log(np.column_stack((reference['frozen_lapse'],reference['frozen_p']))))
        # The first longitude is free in the interior; both actual hard angular labels are retained on open ends.
        x=np.unique(np.r_[np.linspace(0,1,76),.003,.014,.035,.972,.992])
        u=PER*np.arange(240)/240
        pos=obj.representation(x,u);speed=mag(pos[2])
        R=np.fft.rfft(speed,axis=1)/len(u)
        self.k=np.arange(1,35)
        coef=R[:,1:len(self.k)+1]/(1j*self.k[None,:]*R[:,:1])
        self.bank=CubicSpline(x,coef)
        self.degree=3
        self.knots=np.r_[np.zeros(4),.22,.46,.74,np.ones(4)]
        nr=len(self.knots)-4;self.basis=BSpline(self.knots,np.eye(nr),3)
        self.f=np.array([0,2,2,4,4])
        self.off=np.array([0.,0.,-np.pi/2,0.,-np.pi/2])
        self.nr=nr;self.n=nr*len(self.f)

    def radial(self,x):
        c,cx,_=window(x)
        b=self.basis(x);bx=self.basis(x,1)
        return c[:,None]*b,c[:,None]*bx+cx[:,None]*b

    def wave(self,q,u,coeff):
        b,bx=self.radial(q)
        th=u[:,None]*self.f+self.off
        h=np.cos(th);du=-np.sin(th)*self.f
        a=coeff.reshape(self.nr,len(self.f))
        ba=b@a
        return np.sum(ba*h,axis=1),np.sum((bx@a)*h,axis=1),np.sum(ba*du,axis=1)

    def clock(self,x,u,ct,cw,cr,output=False):
        f,fx,fu=self.wave(x,u,ct);t=x+f
        if t.min()<-.07 or t.max()>1.07:
            raise ValueError('Latitude left the radial chart')
        tx=1+fx;tu=fu
        g,gx,gu=self.wave(t,u,cw)
        co=self.bank(t);cp=self.bank(t,1)
        phase=np.exp(1j*u[:,None]*self.k)
        c,cx,_=window(t)
        ori=2*np.sum(co*(phase-1),axis=1).real
        orix=2*np.sum(cp*(phase-1),axis=1).real
        oriu=2*np.sum(co*phase*(1j*self.k),axis=1).real
        w=u+c*ori+g
        wt=c*orix+cx*ori+gx
        wu=1+c*oriu+gu
        b,_=self.radial(t)
        a,p=np.exp(self.ref(t)+b@cr.reshape(self.nr,2)).T
        return t,w,tx,tu,wt,wu,a,p

def directed_pairs(X,N,hard,r,count):
    h,hn=hard
    cloud=np.vstack((X,h));normal=np.vstack((N,hn))
    tree=cKDTree(cloud)
    result=[]
    for sign in [-1,1]:
        src=np.arange(len(cloud))
        near=tree.query(cloud+sign*r*normal,k=min(35,len(cloud)))[1]
        d=cloud[near]-cloud[:,None,:]
        ds=np.sum(d*d,axis=-1)
        ratios=sign*2*r*np.sum(d*normal[:,None,:],axis=-1)/np.maximum(ds,.0001)
        ratios[(ds<.045**2)|((src[:,None]>=len(X))&(near>=len(X)))]=-np.inf
        best_j=np.argmax(ratios,axis=1)
        scores=ratios[src,best_j]
        order=np.argsort(scores)[::-1]
        selected=[]
        for i in order:
            if not np.isfinite(scores[i]):break
            if any(mag(cloud[i]-cloud[it])<.065 for it in selected):continue
            selected.append(i)
            if len(selected)>=count:break
        result.extend((int(i),int(near[i,best_j[i]]),sign) for i in selected)
    return np.asarray(result,dtype=int)

class Fit:
    def __init__(self,labels,nc,hard,cfg):
        self.labels=labels;self.nc=nc;self.hard=hard;self.cfg=cfg
        self.bounds=np.array([.020]*nc+[.024]*labels.n+[.065]*labels.n+[.05]*(2*labels.nr))
        self.co=np.zeros(len(self.bounds))

    def split(self,co):
        n=self.labels.n;j=self.nc
        return co[:j],co[j:j+n],co[j+n:j+2*n],co[j+2*n:]

    def read(self,data,co,pairs,geometry=None,report=False):
        cs,ct,cw,cr=self.split(co)
        jets=changed(data,cs) if geometry is None else geometry
        X,dx,du=jets[:3]
        N,prin,area=spectral_geometry(jets)
        t,w,tx,tu,wt,wu,a,p=self.labels.clock(data['x'],data['u'],ct,cw,cr)
        # Invert the triangular map exactly on every sampled source point.
        safe_tx=np.maximum(tx,.05);safe_wu=np.maximum(wu,.05)
        ut=-wt/safe_wu;uw=1/safe_wu
        xt=(1-tu*ut)/safe_tx;xw=-tu*uw/safe_tx
        V=(dx*xt[:,None]+du*ut[:,None])/a[:,None]
        U=(dx*xw[:,None]+du*uw[:,None])/p[:,None]
        e,f,g=dot(V,V)-1,dot(V,U),dot(U,U)-1
        if report:
            err=(abs(e+g)+np.hypot(e-g,2*f))/2
            j=int(np.argmax(err));k=np.unravel_index(np.argmax(abs(prin)),prin.shape)[0]
            out=dict(gram=float(err[j]),mean_gram=float(np.mean(err)),peak_gram=[float(data['x'][j]),float(data['u'][j])],
                max_curvature=float(np.max(abs(prin))),peak_curvature=[float(data['x'][k]),float(data['u'][k])],
                orientation=[float(tx.min()),float(wu.min())],minimum_native_area=float(area.min()),
                cross=float(np.max(abs(f))),radial=float(np.max(abs(e))),angular=float(np.max(abs(g))))
            return out,dict(X=X,N=N,t=t,w=w,tx=tx,wu=wu,a=a,p=p,metric_error=err,principal=prin)
        ways=np.arange(6)*np.pi/6;c=np.cos(ways);s=np.sin(ways)
        metric=(e[:,None]*c**2+2*f[:,None]*c*s+g[:,None]*s**2).ravel()
        # A half-turn is orientation preserving, so the two paired controls use the same normal sign.
        if len(pairs):
            h,hn=self.hard
            xx=np.vstack((X,h));nn=np.vstack((N,hn));i,j,sign=pairs.T
            d=xx[j]-xx[i];ball=sign*2*self.cfg['radius']*dot(d,nn[i])/np.maximum(dot(d,d),1e-8)
        else:
            ball=np.array([])
        return [metric,prin.ravel()/self.cfg['curvature_goal'],ball],np.r_[tx,wu]

    def valuation(self,data,co,pairs):
        try:
            raw,ori=self.read(data,co,pairs)
        except (ValueError,FloatingPointError):
            return np.inf,[np.inf]*3
        norms=[np.max(abs(raw[0])),np.max(abs(raw[1])),np.max(raw[2],initial=0.)]
        score=np.dot(self.cfg['weights'],[norms[0],max(0.,norms[1]-1),max(0.,norms[2]-1)])
        if ori.min()<.11 or not np.isfinite(score):
            score=np.inf
        return float(score),list(map(float,norms))

    def step(self,work,guard,active):
        co=self.co
        def select(data):
            jets=changed(data,self.split(co)[0]);n,_,_=spectral_geometry(jets)
            return directed_pairs(jets[0],n,self.hard,self.cfg['radius'],32)
        pairs,gpairs=select(work),select(guard)
        y,ori=self.read(work,co,pairs)
        ids=np.asarray(active,dtype=int)
        matrices=[np.zeros((len(a),len(ids))) for a in y];Jori=np.zeros((len(ori),len(ids)))
        fixed=changed(work,self.split(co)[0])
        for j,k in enumerate(ids):
            pert=co.copy();pert[k]+=3e-5
            r,v=self.read(work,pert,pairs,None if k<self.nc else fixed)
            for J,b,original in zip(matrices,r,y):
                J[:,j]=(b-original)/3e-5
            Jori[:,j]=(v-ori)/3e-5
        rows=[];rhs=[]
        for i,(J,b) in enumerate(zip(matrices,y)):
            signs=[1] if i==2 else [-1,1]
            for sign in signs:
                block=np.pad(sign*J,((0,0),(0,3)));block[:,len(ids)+i]=-1
                rows.append(block);rhs.append(float(i>0)-sign*b)
        rows.append(np.pad(-Jori,((0,0),(0,3))));rhs.append(ori-.14)
        ans=linprog(np.r_[np.zeros(len(ids)),self.cfg['weights']],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                    bounds=[(-self.bounds[k],self.bounds[k]) for k in ids]+[(0,None)]*3,method='highs')
        if not ans.success:
            return dict(status=ans.message,accepted=0.)
        d=np.zeros_like(co);d[ids]=ans.x[:len(ids)]
        cost,stats=self.valuation(guard,co,gpairs)
        choices=[]
        for amplitude in [1.,.55,.28,.13]:
            a,b=self.valuation(guard,co+amplitude*d,gpairs)
            if a<cost-1e-6:choices.append((a,amplitude,b))
        if not choices:return dict(accepted=0.,old=stats,cost=cost)
        a,amp,b=min(choices)
        self.co=co+amp*d
        return dict(accepted=amp,old=stats,new=b,cost=a,pairs=len(pairs))

def quarter_read(data,field,cap,left,u,r):
    from scipy.spatial.distance import cdist
    n,m=data['dims']
    t=field['t'].reshape(n,m);w=field['w'].reshape(n,m);y=field['X'].reshape(n,m,3)
    targets=PER*np.arange(64)/64
    ring=[]
    for v in np.linspace(0.,1.,35):
        a=np.array([np.interp(v,t[:,i],w[:,i]) for i in range(m)])
        if np.any(np.diff(a)<=0):
            return dict(error='The sampled inverse label lost its ordering')
        xx=np.stack([np.array([np.interp(v,t[:,i],y[:,i,k]) for i in range(m)]) for k in range(3)],axis=1)
        ring.append(np.array([np.interp(targets,a,xx[:,k],period=PER) for k in range(3)]).T)
    ring.extend(list(cap.jet(np.linspace(0,cap.cut,15)[:,None],targets[None,:])[0]))
    ring.append(np.array([np.interp(targets,u,left[:,k],period=PER) for k in range(3)]).T)
    ring.append(np.tile([0,0,1.06],(64,1)))
    p=np.array(ring)
    a=p.reshape(-1,3);b=np.roll(p,-16,axis=1).reshape(-1,3);peak=0
    for i in range(0,len(a),65):
        d=cdist(a[i:i+65],a);q=cdist(b[i:i+65],b);ok=d<2*r
        peak=max(peak,float(np.max(q[ok]-1.000002*2*r*np.arcsin(d[ok]/(2*r)))))
    return dict(interpolated_chord_excess=peak)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());out=Path(sys.argv[2]);beg=time.perf_counter_ns()
    z=np.load('restored-fine.npz');xh=z['cloud_X'].reshape(-1,3);nh=z['cloud_N'].reshape(-1,3)
    xh,nh=sparse(xh,nh/mag(nh)[:,None],1100)
    raw=Path('physical-longitude-8-1-1-definition.npz');base=Path('two-ended-spatial-turn-8-registered-definition.npz')
    obj,par,d=restore(raw,base)
    cut,bend,pole,axis,hard_phase,*_=par
    cap=ReleasedReceiver(cut,bend,pole,axis,start=.17)
    cx,cn=cap.cloud(27,113);hard=(np.vstack((xh,cx)),np.vstack((nh,cn)))
    small=sparse(hard[0],hard[1],600)
    class Shift:
        def __init__(self):self.cut=cut
        def jet(self,r,u):return cap.jet(r,u+hard_phase)
    rec=dict(definition_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),turns_sha256=hashlib.sha256(base.read_bytes()).hexdigest(),
             old_LP_or_flow_integrations=0,steps=[],versions=[])
    def save():
        rec['elapsed_ns']=time.perf_counter_ns()-beg
        f=out/'summary.tmp';f.write_text(json.dumps(rec,indent=2,default=clean)+'\n');f.replace(out/'summary.json')
    save()
    work=dataset(obj,np.unique(np.r_[np.linspace(.006,.994,26),.10,.145,.182,.193,.21,.242,.27,.315]),PER*np.arange(52)/52)
    guard=dataset(obj,np.unique(np.r_[np.linspace(.007,.993,43),.105,.151,.183,.19,.199,.23,.263,.287,.326,.876]),PER*(np.arange(77)+.31)/77)
    centers=stations(work,cfg['controls'])
    initialize_geometry(work,centers,True);initialize_geometry(guard,centers,True)
    labels=Labels(obj,d)
    opt=Fit(labels,len(centers),small,cfg)
    versions=[('initial',opt.co.copy())]
    for phase,limit in [('material',cfg['material_steps']),('joint',cfg['joint_steps'])]:
        active=range(len(centers),len(opt.co)) if phase=='material' else range(len(opt.co))
        accepted=0
        for step in range(limit):
            row=opt.step(work,guard,active);row.update(phase=phase,step=step)
            rec['steps'].append(row);print('WHOLE_MATERIAL_STEP',json.dumps(row,default=clean),flush=True);save()
            if not row['accepted']:break
            accepted+=1
        if accepted:
            versions.append((phase,opt.co.copy()))
    # Record and freeze the full field, both charts, and every control on the original count of variables.
    np.savez_compressed(out/'whole-world-controls-and-coordinate-definition.npz',
        centers=np.array([s[0] for s in centers]),directions=np.array([s[1] for s in centers]),
        supports=np.array([s[2] for s in centers]),longitude_x=labels.bank.x,longitude_c=labels.bank.c,
        reference_x=labels.ref.x,reference_c=labels.ref.c,radial_knots=labels.knots,
        names=np.array([z[0] for z in versions]),coefficients=np.array([z[1] for z in versions]))
    for name,co in versions:rec['versions'].append(dict(name=name,observations=[]))
    for nr,nu,off in cfg['held']:
        xx=np.unique(np.r_[0.,1.,(np.arange(nr)+off)/nr,.001,.004,.009,.018,.034,.087,.145,.183,.191,.206,.231,.277,.31,.914,.969,.992,.997])
        uu=layout(nu,1+off)
        obs=initialize_geometry(dataset(obj,xx,uu),centers,False)
        for j,(name,co) in enumerate(versions):
            stat,field=opt.read(obs,co,[],report=True)
            nr0,nu0=obs['dims']
            coords=field['X'].reshape(nr0,nu0,3);normals=field['N'].reshape(nr0,nu0,3)
            stat['signed_world']=with_hard(dict(X=coords,N=normals),hard,cfg['radius'])
            stat['quarter']=quarter_read(obs,field,Shift(),z['X'],z['u'],cfg['radius'])
            stat['grid']=[nr0,nu0]
            rec['versions'][j]['observations'].append(stat)
            print('WHOLE_MATERIAL_RESULT',json.dumps(dict(name=name,**stat),default=clean),flush=True);save()
            if name==versions[-1][0]:
                np.savez_compressed(out/('whole-world-held-'+str(nu)+'.npz'),native_x=xx,native_u=uu,**field)
    rec['complete']=True;save()
    print('WHOLE_MATERIAL_TOTAL',json.dumps(dict(stages=len(versions),steps=len(rec['steps']),elapsed_ns=rec['elapsed_ns'])),flush=True)

if __name__=='__main__':
    main()
