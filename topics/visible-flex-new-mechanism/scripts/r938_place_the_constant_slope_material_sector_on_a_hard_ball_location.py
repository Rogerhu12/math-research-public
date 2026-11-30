"""A positive-area patch of the actual constant-slope material placed at an attained hard-ball location."""
import numpy as np
from scipy.interpolate import BSpline
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import Grid as Prior,EDGE,END,FLAT,material,scalar
from r938_normalized_middle_curve_and_two_independent_meridian_bending_planes import MID
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import rotate
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import (
     hard,side,radial_root,RI,RB,T,MARKS,sample_marks,BUFFER,SIX,ZTOP,fields)
from r859_material_two_jets_with_variations import variable

def norm(a):return np.linalg.norm(a,axis=-1)
def unit(a):
    v=norm(a)
    if np.any(v<1e-11) or not np.isfinite(v).all():raise ValueError('singular patch frame')
    return a/v[...,None]
def window(x,inner,outer):
    if not 0<inner<outer:raise ValueError('bad smooth support')
    raw=(np.abs(x)-inner)/(outer-inner);v=np.clip(raw,0.,1.)
    s=v**4*(35+v*(-84+v*(70-20*v)))
    der=140*v**3*(1-v)**3
    sec=420*v**2*(1-v)**2*(1-2*v)
    mask=(raw>0)&(raw<1)
    return (1-s,-np.where(mask,der*np.sign(x)/(outer-inner),0.),
            -np.where(mask,sec/(outer-inner)**2,0.))
def product(z,y):
    a,b,c,d,e,f=z;p,t,v,ss,sp,pp=y
    extra=(None,)*(p.ndim-a.ndim)
    w=lambda x:x[(...,)+extra]
    return np.stack((w(a)*p,w(b)*p+w(a)*t,w(c)*p+w(a)*v,
          w(d)*p+2*w(b)*t+w(a)*ss,w(e)*p+w(b)*v+w(c)*t+w(a)*sp,
          w(f)*p+2*w(c)*v+w(a)*pp),axis=2)

def refined_basis(s,p):
    # Ten broad clamped splines and eight compact radial windows. The latter also carry modes 8 and 12.
    knots=np.r_[np.repeat(EDGE,6),(.13,.35,.68,1.02,1.38,1.76,2.12,2.55,3.02,3.46),np.repeat(END-FLAT,6)]
    bs=BSpline(knots,np.eye(len(knots)-6),5)
    broad=[];local=[]
    for j in range(3):
        z=bs(np.clip(s,EDGE,END-FLAT),nu=j)[:,3:-3];z[(s<=EDGE)|(s>=END-FLAT)]=0.;broad.append(z)
        zz=[]
        for c,h in ((.13,.12),(.169,.14),(.29,.20),(.87,.43),(1.61,.45),(1.82,.40),(2.46,.46),(3.43,.28)):
            t=(s-c)/h;inside=abs(t)<1;v=np.maximum(0.,1-t*t)
            val=(v**3,-6*t*v*v/h,(-6*v*v+24*t*t*v)/h**2)[j]
            zz.append(np.where(inside,val,0))
        local.append(np.stack(zz,axis=-1))
    def trig(orders,j):
        out=[np.ones(len(p)) if j==0 else np.zeros(len(p))]
        for k in orders:out.extend((k**j*np.cos(k*p+j*np.pi/2),k**j*np.sin(k*p+j*np.pi/2)))
        return np.stack(out,axis=1)
    arr=[]
    for i,j in SIX:
        one=np.einsum('sa,pb->spab',broad[i],trig((1,2,3,4,5,6),j)).reshape(len(s),len(p),-1)
        two=np.einsum('sa,pb->spab',local[i],trig((1,2,4,6,8,12),j)).reshape(len(s),len(p),-1)
        arr.append(np.concatenate((one,two),axis=-1))
    return np.stack(arr,axis=2)

class PatchGrid(Prior):
    def __init__(self,nr,na,parent,start,extra_rings=()):
        super().__init__(nr,na,parent)
        for s0 in extra_rings:
            if np.any(abs(self.s-s0)<1.e-10):continue
            i=int(np.searchsorted(self.s,s0));cut=self.active_start+i*na;tri=self.tri
            crossing=(tri.min(axis=1)<cut)&(tri.max(axis=1)>=cut)
            if np.sum(crossing)!=2*na:raise ValueError('unexpected moving-strip mesh adjacency')
            old=tri[~crossing];pieces=[old+(old>=cut)*na];j=np.arange(na)
            for base in (cut-na,cut):
                a=base+j;b=a+na
                pieces.extend((np.stack((a,b,np.roll(b,-1)),axis=1),np.stack((a,np.roll(b,-1),np.roll(a,-1)),axis=1)))
            self.tri=np.concatenate(pieces);self.s=np.insert(self.s,i,s0);self.active_stop+=na;self.ringcount+=1
        if extra_rings:
            self.six,self.basis=fields(self.s,self.phi);self.d=material(self.s)[0]
            self._jets.cache_clear()
            self.retain=self._jets(np.asarray(parent,dtype='<f8').tobytes());self.B=scalar(self.s,self.phi)
        self.old=self.retain+self.B@start.reshape(-1,3);self.old_basis=refined_basis(self.s,self.phi)
    def set_patch(self,offer):
        s0=MID;p0=0.;p=(self.phi-p0+np.pi)%(2*np.pi)-np.pi
        ds=self.s-s0
        a=window(ds,offer['inner_radial'],offer['outer_radial'])
        b=window(p,offer['inner_angle'],offer['outer_angle'])
        w=tuple(a[i][:,None]*b[j][None,:] for i,j in SIX)
        if not (EDGE+BUFFER+1<s0-offer['inner_radial'] and
            s0+offer['inner_radial']<EDGE+BUFFER+1+1.5 and s0-offer['outer_radial']>EDGE and
            s0+offer['outer_radial']<END-FLAT):raise ValueError('registered support left its true material domain')
        ds=ds[:,None,None];d,u,A=map(float,material(s0))
        if u==0 or A!=0:raise ValueError('the selected section is not the intended constant slope')
        T0=np.asarray(offer['T'],float);V0=np.asarray(offer['V'],float);P=np.asarray(offer['anchor_phase0'],float)
        C=np.cos(u*p)[:,None]*T0+np.sin(u*p)[:,None]*V0
        B=-np.sin(u*p)[:,None]*T0+np.cos(u*p)[:,None]*V0
        rad=d+u*ds;rep=lambda x:np.broadcast_to(x,self.old.shape[:2]+(3,))
        six=tuple(map(rep,((P-d/u*T0)+(rad/u)*C,C,rad*B,0*C,u*B,-u*rad*C)))
        self.retain=self.old+product(w,six)-product(w,np.moveaxis(self.old,-2,0))
        complement=(1-w[0],)+tuple(-v for v in w[1:])
        self.B=product(complement,np.moveaxis(self.old_basis,-2,0));self._added.cache_clear()
        self.anchor=self.active_start+int(np.flatnonzero(self.s==s0)[0])*self.na
    def joint_at_anchor(self,q,target_phase,phase):
        source_phase=0 if target_phase else phase
        j=self.anchor+round(source_phase*self.na/(2*np.pi))
        return j

def hardcloud():
    a=np.arange(64)*2*np.pi/64
    rr=np.linspace(0.,float(radial_root(EDGE)),12)[:,None];p=a[None,:]
    x=rr*np.cos(p)-rr**3*np.cos(3*p)/3;y=rr*np.sin(p)+rr**3*np.sin(3*p)/3;z=rr**2*np.cos(2*p)
    P=np.stack((x,y,z),axis=-1).reshape(-1,3);den=1+rr**2
    N=np.stack(np.broadcast_arrays(-2*rr*np.cos(p)/den,2*rr*np.sin(p)/den,(1-rr**2)/den),axis=-1).reshape(-1,3)
    th=np.linspace(0,np.pi,97);r,z,s,c,_=side(th)
    def rings(r,z):return np.stack(np.broadcast_arrays(r[:,None]*np.cos(p),r[:,None]*np.sin(p),z[:,None]),axis=-1).reshape(-1,3)
    wall=rings(r,z);wn=rings(s,c)
    bottom=rings(np.linspace(0.,RI,23),np.full(23,z[-1]))
    extra=[]
    for cx,cy,r0 in MARKS:
        for level in (0.,.35,.7,1.):
            extra.extend(zip(cx+level*r0*np.cos(a),cy+level*r0*np.sin(a)))
    xy=np.r_[bottom[:,:2],np.asarray(extra)];h,bn=sample_marks(*xy.T)
    bottom=np.c_[xy,z[-1]-h]
    return (P,N),(np.vstack((wall,bottom)),np.vstack((wn,bn)))

def offers(result,reference,settings):
    den=result['scale'];A,W=hardcloud()
    mid_index=int(np.flatnonzero(reference.s==MID)[0])
    original=reference.old[mid_index,0]
    phases=np.array([np.pi/2,np.pi,np.pi/4])
    rays=[np.array((0.,0.,1.)),np.array((0.,0.,-1.))]
    span=np.linspace(-.95,.95,11)
    for zz in span:
        for j in range(12):
            u=j*2*np.pi/12;r=np.sqrt(1-zz**2)
            rays.append(np.array([r*np.cos(u),r*np.sin(u),zz]))
    dirs=np.array(rays);pool=[]
    for branch in result['branches']:
        inside=branch['branch']=='inside'
        for choice_id,(margin,box,tag) in enumerate(branch['examples_satisfying_selected_inequalities'][:12]):
            values=np.array([int(a[0])/den for a in box]);x,y,z,D=values;rad=.1*D;rho=.3*D
            for ang in phases:
                for sign_x in (-1.,1.):
                    center=np.array([sign_x*x,y,z]);P=rotate(center,-ang)
                    ai=int(np.flatnonzero(reference.s==EDGE)[0]);bi=int(np.flatnonzero(reference.s==END-FLAT)[0])
                    distA=norm(P-reference.old[ai,0,0]);distB=norm(P-reference.old[bi,0,0])
                    if distA>1.000002*(MID-EDGE) or distB>1.000002*(END-FLAT-MID):continue
                    angle_id=branch['actual_source_normal_and_two_angle_choices'][choice_id][1]
                    c0=24-angle_id;s0=angle_id;denom=c0*c0+s0*s0
                    nz=(c0*c0-s0*s0)/denom;nr=2*c0*s0/denom;re=unit(np.r_[P[:2],0.])
                    normals=np.vstack((nr*re+[0,0,nz],dirs))
                    # Hard sets in the target frame and in the original source frame.
                    forw=A[0]+(rad if inside else -rad)*A[1]
                    wall=W[0]+(rad if inside else -rad)*W[1]
                    target_clear=min(norm(center-forw).min(),norm(center-wall).min())-(rad+rho)
                    own=np.vstack((A[0]-rad*A[1],W[0]-rad*W[1]))
                    # The first physical frame is phase zero. Only actual signed distances select a trial location.
                    normal_budget=[]
                    for nd in normals:
                        ic=P-rad*nd;ec=P+rad*nd
                        # Triangle inequality first filters exact same-orbit target and source sphere pair.
                        self_center=P+(rad if inside else -rad)*nd
                        same=norm(center-self_center)-rho-rad
                        far=D-2*rad-norm(own-ic).max()
                        opposite=norm(own-ec).min()-2*rad
                        normal_budget.append(min(far,opposite,same))
                    k=int(np.argmax(normal_budget));n=normals[k]
                    t0=original[1]+np.cross(original[2]/reference.d[mid_index],n)
                    plane=t0-n*(t0@n)
                    if norm(plane)<1e-8:continue
                    T0=unit(plane);V0=np.cross(n,T0)
                    score=min(target_clear,normal_budget[k])-.018*norm(P-original[0])
                    pool.append(dict(branch=branch['branch'],target_point=center.tolist(),anchor_phase0=P.tolist(),
                       phase_radians=float(ang),nominal_diameter=float(D),source_normal=n.tolist(),
                       endpoint_chords_at_the_actual_phase=[float(distA),float(distB)],directed_normal_index=angle_id,
                       T=T0.tolist(),V=V0.tolist(),hard_sample_clearance=float(target_clear),
                       source_ball_and_counterpart_margin=float(normal_budget[k]),rank_score=float(score),
                       directed_selected_margin_units=int(margin),source_box_limiting_label=tag))
    pool.sort(key=lambda x:-x['rank_score']);selected=[]
    for item in pool:
        if any(norm(np.array(item['anchor_phase0'])-x['anchor_phase0'])<.09 and item['phase_radians']==x['phase_radians'] for x in selected):
            continue
        selected.append(item)
        if len(selected)>=settings['anchor_options']:break
    return selected

def rotating_mixed(grid,q,D):
    # Track fixed spatial samples of the rotating active part at all beta in [0,pi].
    P,N,_,_=grid.state(q,0.);stop=grid.active_stop;t=.1*D
    M,nu=P[:stop],N[:stop];Q,n=P[stop:],N[stop:]
    bad=[]
    for mm,ss,den,kind in ((1,0,1,'moving plus ball'),(-1,0,1,'moving minus ball'),
               (0,1,1,'static plus ball'),(0,-1,1,'static minus ball'),
               (1,-1,4,'two plus-minus centers'),(-1,1,4,'two minus-plus centers')):
        a=M+mm*t*nu;b=Q+ss*t*n;br=np.hypot(b[:,0],b[:,1])
        best=None
        for at in range(0,len(a),96):
            x=a[at:at+96];dx=x[:,0,None];dy=x[:,1,None]
            dotp=dx*b[None,:,0]+dy*b[None,:,1]
            sine=dx*b[None,:,1]-dy*b[None,:,0]
            inner=sine>0
            line=(np.hypot(dx,dy)-br[None,:])**2
            sign=np.where(dotp>=0,1.,-1.)
            endpoint=(dx-sign*b[None,:,0])**2+(dy-sign*b[None,:,1])**2
            dist=np.where(inner,line,endpoint)+(x[:,2,None]-b[None,:,2])**2
            i,j=np.unravel_index(np.argmin(dist),dist.shape)
            ang=(np.arctan2(sine[i,j],dotp[i,j]) if inner[i,j] else 0. if sign[i,j]>0 else np.pi)
            cur=(float(dist[i,j]),at+int(i),stop+int(j),float(ang))
            if best is None or cur<best:best=cur
        ds,i,j,beta=best
        bad.append(dict(kind=kind,moving=i,stationary=j,angle=beta,moving_offset=mm,static_offset=ss,
             radius_squared_multiplier=den,raw_signed_margin=ds-den*t*t,violation=float(1-ds/(den*t*t)),
             moving_label=grid.label(i),stationary_label=grid.label(j)))
    return bad

def rotating_rows(ob,buf):
    t=.1*ob.D;P,N=ob.states[0][:2]
    for r in ob.r['rotating_mixed']:
        value=r['violation']
        if value<-.02:continue
        i=r['moving'];j=r['stationary'];a=r['angle'];mm=r['moving_offset'];ss=r['static_offset']
        v=rotate(P[i]+mm*t*N[i],a)-P[j]-ss*t*N[j];f=r['radius_squared_multiplier']
        cov=-2*v/(f*t*t);c=rotate(cov,-a)
        J=ob.point(0,i,c,mm*t*c)-ob.point(0,j,cov,ss*t*cov)
        J+=(.1*(c@(mm*N[i])-cov@(ss*N[j]))+2*(v@v)/(f*t*t*ob.D))*ob.jd
        buf.add('actual worst yaw of two moving and fixed offsets',J,value,.8)
