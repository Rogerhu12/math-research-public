"""Compute the localized straight-ray registration of one actual complete parallel.

An eight-piece Bernstein cover includes every point on the true rational
knot mesh. Its distance-based C4 scalar world mask avoids smoothing away
from that mesh. All material second derivatives below refer to one atlas.
"""
from fractions import Fraction
from pathlib import Path
import json
import time

import numpy as np
from flint import ctx
from scipy.spatial import cKDTree

import r940_integrate_the_fixed_two_mark_transverse_world_flow_and_its_full_second_variation_at_arbitrary_material_labels as atlas

chart=atlas.chart
WIDTH=1/64
MASK_GRID=WIDTH/32
D=atlas.D
pairs=atlas.PAIRS


def split_polygons(poly):
    left=[];right=[];cur=poly
    for n in range(6):
        left.append(cur[...,0,:]);right.append(cur[...,-1,:])
        if n<5:cur=(cur[...,:-1,:]+cur[...,1:,:])/2
    return np.stack((np.stack(left,axis=-2),np.stack(right[::-1],axis=-2)),axis=-3)


def all_centers(raw):
    mp=raw.mp
    net=mp.under.data.astype(float)/mp.under.denom
    total=[]
    for axis in (0,1):
        c=net[:,:,:,0,:] if axis==0 else net[:,:,0,:,:]
        for i in range(3):
            c=split_polygons(c).reshape(96,32,2**(i+1),6,3)
        m=np.einsum('...ic,i->...c',c,np.array([1,5,10,10,5,1])/32)
        rad=np.linalg.norm(c-m[...,None,:],axis=-1).max(axis=-1)
        ij=np.stack(np.meshgrid(np.arange(96),np.arange(32),np.arange(8),indexing='ij'),axis=-1).reshape(-1,3)
        p=ij[:,:2].astype(float)
        p[:,axis]+=(ij[:,2]+.5)/8
        p/=np.array([96,32])
        total.append((p,rad.ravel()))
    p=np.vstack([v[0] for v in total]);rad=np.hstack([v[1] for v in total])
    centers=np.concatenate([raw(x)[:,0] for x in np.array_split(p,64)])
    # Continuous real upper expression for every actual ambient layer.
    one,two,last=raw.parts
    L1=1+np.linalg.norm(np.asarray(mp.under.Aworld,float)-np.eye(3))
    for _,b,M in one:L1+=np.linalg.norm(b)*np.sqrt(float(mp.u1))+2*np.linalg.norm(M)
    L2=1+sum(2*np.linalg.norm(M) for _,b,M in two)
    L3=1+np.linalg.norm(np.asarray(mp.lin,float)-np.eye(3))+sum(2.5*abs(k)*.73 for c,n,k,iv in last)
    w0=atlas.par.restore.VALUE_WIDTH
    w2=atlas.par.restore.CURVATURE_WIDTH
    L4=1+np.linalg.norm(np.einsum('j,jab->ab',raw.weights[:5],atlas.base.previous.B))+np.sum(abs(raw.weights[5:]))/atlas.base.SCALE
    L5=1+sum(2.081*np.sum(abs(weights[::2]))/w0+.387*w2*np.sum(abs(weights[1::2])) for cen,norm,weights in raw.contact)
    L=1.0001*L1*L2*float(mp.s)*L3*L4*L5
    return centers,L*rad+1.e-7,L


def cardinal_world(nodes,x,spacing,coeff):
    u=x[:,None,:]/spacing-nodes+3
    weights=[np.nan_to_num(atlas.CARDINAL(u,nu=j),nan=0.)/spacing**j for j in range(3)]
    mid=coeff[:,0]
    values=[]
    for order in atlas.ORDERS:
        q=weights[order[0]][:,:,0]*weights[order[1]][:,:,1]*weights[order[2]][:,:,2]
        b=np.einsum('pn,pn->p',q,coeff-mid[:,None])
        values.append(b if sum(order) else b+mid)
    arr=np.asarray(values).T
    return arr[:,0,None],arr[:,None,1:4],arr[:,[4,5,6,5,7,8,6,8,9]].reshape(-1,1,3,3)


def compose_ambient_jets(W,v,j,h):
    out=np.empty((len(W),6,v.shape[-1]))
    out[:,0]=v
    out[:,1:]=np.einsum('pab,pib->pia',j,W[:,1:])
    for k,(i,l) in enumerate(pairs,3):
        out[:,k]+=np.einsum('pabc,pb,pc->pa',h,W[:,1+i],W[:,1+l])
    return out


def product(a,b):
    y=a*b[:,0:1]+a[:,0:1]*b
    y[:,0]=a[:,0]*b[:,0]
    for k,(i,j) in enumerate(pairs,3):
        y[:,k]+=a[:,1+i]*b[:,1+j]+a[:,1+j]*b[:,1+i]
    return y


def scalar_function(a,v,g,h):
    out=a*g[:,None,None]
    out[:,0,0]=v
    for k,(i,j) in enumerate(pairs,3):
        out[:,k,0]+=h*a[:,1+i,0]*a[:,1+j,0]
    return out


class LocalChart:
    def __init__(self,model,raw,t,pins):
        self.model=model;self.raw=raw;self.time=t
        centers,self.radii,self.bound=all_centers(raw)
        self.centers=centers;self.tree=cKDTree(centers);self.rmax=self.radii.max()
        self.mask_cache={}
        W=raw(pins)
        _,ns,_,sh=atlas.seam.tensor(W,raw.sign)
        self.eta=min(1/16,np.linalg.norm(W[1,0]-W[0,0])/4)
        self.eta_jet=min(self.eta,1/1024)
        atlas.GRID=min(1/4096,self.eta/128)
        self.field=atlas.WorldField(raw,pins)
        self.field.marks=[]
        basic,_,_=self.base(pins)
        self.pin_rows=list(zip(W[:,0],ns,sh,ns-basic[:,0]))

    def distance(self,x):
        out=np.full(len(x),4*WIDTH+10*MASK_GRID)
        groups=self.tree.query_ball_point(x,self.rmax+3*WIDTH)
        for j,ii in enumerate(groups):
            if len(ii):
                out[j]=max(0.,np.min(np.linalg.norm(self.centers[ii]-x[j],axis=1)-self.radii[ii]))
        return out

    def mask(self,W):
        x=W[:,0]
        dist=self.distance(x)
        near=dist<=WIDTH-3*np.sqrt(3)*MASK_GRID
        far=dist>=2*WIDTH+3*np.sqrt(3)*MASK_GRID
        which=np.flatnonzero(~(near|far))
        out=np.zeros((len(x),6,1));out[near,0,0]=1.
        if len(which):
            y=x[which]
            nodes=np.floor(y/MASK_GRID).astype(np.int64)[:,None,:]+atlas.OFFSETS
            keys=[tuple(key) for key in nodes.reshape(-1,3)]
            missing=list(dict.fromkeys(key for key in keys if key not in self.mask_cache))
            if missing:
                vals=np.clip(2-self.distance(np.asarray(missing)*MASK_GRID)/WIDTH,0,1)
                self.mask_cache.update(zip(missing,vals))
            coeff=np.array([self.mask_cache[k] for k in keys]).reshape(len(y),-1)
            v,j,h=cardinal_world(nodes,y,MASK_GRID,coeff)
            out[which]=compose_ambient_jets(W[which],v,j,h)
        return out,near,far

    def base(self,p):
        W=self.raw(p)
        chi,near,far=self.mask(W)
        U=np.zeros_like(W)
        no=np.flatnonzero(~near)
        if len(no):
            # Each such material point lies away from every original knot.
            # The center field need not be differentiated on the knot itself.
            y,x=atlas.seam.jet.all_jets(self.model,self.time,p[no]%1,D)
            U[no]=(y-x)/D
        yes=np.flatnonzero(~far)
        if len(yes):
            v,j,h=self.field.jet(W[yes,0],p[yes])
            smooth=compose_ambient_jets(W[yes],v,j,h)
            U[yes]+=product(chi[yes],smooth-U[yes])
        return U,W,(near,far)

    def guide(self,p):
        v,W,mask=self.base(p)
        for P,n,S,delta in self.pin_rows:
            diff=W.copy();diff[:,0]-=P
            sq=np.sum(product(diff,diff),axis=-1,keepdims=True)
            good=sq[:,0,0]<self.eta**2
            if np.any(good):
                u=1-sq[good,0,0]/self.eta**2
                bump=scalar_function(sq[good],u**4,-4*u**3/self.eta**2,12*u**2/self.eta**4)
                v[good]+=bump*delta
        for P,n,S,_ in self.pin_rows:
            diff=W.copy();diff[:,0]-=P
            sq=np.sum(product(diff,diff),axis=-1,keepdims=True)
            good=sq[:,0,0]<self.eta_jet**2
            if not np.any(good):continue
            q=sq[good,0,0]
            low=q<=self.eta_jet**2*np.exp(-24.)
            u=np.zeros(len(q));u[low]=1.
            active=~low
            a=np.log(self.eta_jet**2/q[active])/24
            u[active]=a**3*(10-15*a+6*a*a)
            g=np.zeros(len(q));h=g.copy()
            fp=30*a*a*(1-a)**2
            fpp=60*a*(1-a)*(1-2*a)
            g[active]=-fp/(24*q[active]);h[active]=(fpp/24**2+fp/24)/q[active]**2
            b=scalar_function(sq[good],u,g,h)
            linear=-diff[good]@S;linear[:,0]+=n
            v[good]+=product(b,linear-v[good])
        return v,W,mask

    def evaluate(self,p):
        v,W,(near,far)=self.guide(p)
        s=np.full(len(p),D)
        for _ in range(6):
            y=W[:,0]+s[:,None]*v[:,0]
            foot,u,n,S=self.raw.foot(y,p)
            den=np.sum(n*v[:,0],axis=1)
            if min(den)<=.945:
                raise ArithmeticError(('lost physical transversality',min(den)))
            if abs(u-D).max()<2e-13:break
            s-=(u-D)/den
        else:raise ArithmeticError('level Newton')
        T=W[:,1:3]+s[:,None,None]*v[:,1:3]
        si=-np.einsum('pab,pb->pa',T,n)/den[:,None]
        T+=si[:,:,None]*v[:,None,0]
        end=np.empty_like(W);end[:,0]=y;end[:,1:3]=T
        sd=S@np.linalg.inv(np.eye(3)-D*S)
        for k,(i,j) in enumerate(pairs,3):
            Q=W[:,k]+s[:,None]*v[:,k]+si[:,i,None]*v[:,j+1]+si[:,j,None]*v[:,i+1]
            s2=(np.einsum('pi,pij,pj->p',T[:,i],sd,T[:,j])-np.einsum('pi,pi->p',Q,n))/den
            end[:,k]=Q+s2[:,None]*v[:,0]
        return end,dict(fully_raw=int(far.sum()),all_smooth=int(near.sum()),blended=int((~(near|far)).sum()),
                        level_residual=float(abs(u-D).max()),min_speed=float(den.min()),
                        normal_grid_points=len(self.field.samples))

def main():
    tic=time.monotonic();ctx.prec=120
    scene=chart.Scene();model=scene.m;model.outward=scene.gauge
    arr=np.load(next(Path('positive-charts').rglob('positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz')))
    z=chart.grid(19,11,(.331,.719));marks=chart.grid(64,40)[[969,2249]]
    knots=np.array([[77/96, .16433333333333333],[71/96,.6087777777777778],[78/96,.16433333333333333]])
    saved={'fixed_bulk_labels':z,'marks':marks};stats=[]
    for i,t in enumerate((Fraction(0),Fraction(7,8),Fraction(1))):
        c=arr['coefficients'][int(24*t)]/int(arr['Q'])
        beta=arr['origins'][int(48*t)]
        orig,J,J2,res=atlas.second_inverse(c,np.vstack((marks,z))+beta)
        raw=atlas.RawPhase(scene,t)
        geom=LocalChart(model,raw,t,orig[:2])
        y,log=geom.evaluate(orig)
        rz=atlas.compose(y,J,J2)
        native,source=atlas.seam.jet.all_jets(model,t,orig,D)
        seam_p=knots[i]
        ds=[0.]+[sg*2.**-j for j in (20,23,26,29) for sg in (-1,1)]
        nearp=seam_p+np.column_stack((ds,np.zeros(len(ds))))
        along,checks=geom.evaluate(nearp)
        raw_near,_=atlas.seam.jet.all_jets(model,t,nearp,D)
        stops=[float(np.linalg.norm(along[2*j+1,3]-along[2*j+2,3])) for j in range(4)]
        jump=[float(np.linalg.norm(raw_near[2*j+1,3]-raw_near[2*j+2,3])) for j in range(4)]
        norms=np.linalg.norm((y-native).reshape(len(y),6,3),axis=2)
        markcheck=[]
        for j in (0,1):
            exact=atlas.seam.local_hit(model,t,orig[j:j+1],source[j:j+1],raw.sign)[0]
            markcheck.append(float(abs(exact-y[j:j+1]).max()))
        ss=dict(phase=str(t),original_orientation=int(scene.gauge),bernstein_balls=len(geom.radii),
                raw_ambient_lipschitz=geom.bound,largest_ball=float(geom.radii.max()),world_grid=atlas.GRID,
                scalar_mask_grid=MASK_GRID,value_support=geom.eta,first_jet_support=geom.eta_jet,
                marked_six_error=markcheck,bulk_raw_position_first_second_max=norms[2:].max(axis=0).tolist(),
                free_seam_true_second_jump=stops,free_seam_raw_second_jump=jump,bulk=log,seam=checks)
        saved['registered_phase_%d'%i]=rz;saved['raw_material_%d'%i]=orig
        saved['free_seam_points_%d'%i]=nearp;saved['true_free_seam_six_%d'%i]=along
        stats.append(ss)
        print('TRUE LOCALIZED RAYS',ss,flush=True)
    out=dict(phases=stats,seconds=time.monotonic()-tic,bulk_sites=len(z),unit='unscaled physical parallel')
    np.savez_compressed('actual-localized-C2-two-mark-atlas-bulk-and-free-knot-jets.npz',**saved)
    Path('same-localized-ray-atlas-at-all-fixed-bulk-and-free-knot-stations.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)

if __name__=='__main__':
    main()
